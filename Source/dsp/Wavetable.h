#pragma once

#include "Common.h"

namespace vessel::dsp
{
/** Band-limited 2D wavetable bank: N morph frames x 31 mip-levels (3 tables/octave) x 2048 samples with
    4-point cubic Hermite interpolation, read-only once built.
    The built-in table (8 frames, from additive recipes) is shared by every oscillator; imported tables are built
    from raw single-cycle frames off the audio thread (see Tables.h). */
class WavetableBank
{
public:
    static constexpr int kSize       = 2048;
    static constexpr int kFrames     = 8;    // the built-in table
    static constexpr int kMipsPerOct = 3;    // 3 mip tables per octave
    static constexpr int kMips       = 31;   // 10 octaves * 3 + 1
    static constexpr int kStride     = kSize + 3;   // [-1], [0..kSize-1], [kSize], [kSize+1]

    static const WavetableBank& get();

    /** A table from raw frames (numFrames x kSize samples, back to back). Each frame loses its DC and is
        band-limited into 3 mip levels per octave by FFT; the table as a whole is scaled to the built-in 0.9 peak.
        Not for the audio thread (allocates). */
    static std::unique_ptr<WavetableBank> fromFrames (const float* frames, int numFrames);

    int frames() const noexcept { return nFrames; }

    /** Highest harmonic kept at mip level m (3 tables/octave). */
    static int maxHarmonicForMip (int mip) noexcept
    {
        const double h = (double) (kSize / 2) * std::exp2 (-(double) mip / (double) kMipsPerOct);
        return std::clamp ((int) std::floor (h), 1, kSize / 2 - 1);
    }

    /** Choose the mip level that keeps every harmonic below Nyquist at this frequency. */
    static int mipFor (float hz, float sr) noexcept
    {
        const float ratio = (float) kSize * hz / std::max (sr, 1.0f);
        if (ratio <= 1.0f) return 0;
        const float fMip = (float) kMipsPerOct * std::log2 (ratio);
        return std::clamp ((int) std::ceil (fMip), 0, kMips - 1);
    }

    /** Fast 4-point Hermite read on a pre-resolved table pointer with phase already in [0, 1). */
    static inline float readFast (const float* __restrict t, int i, float f) noexcept
    {
        const float y0 = t[i - 1], y1 = t[i], y2 = t[i + 1], y3 = t[i + 2];
        const float c1 = 0.5f * (y2 - y0);
        const float c2 = y0 - 2.5f * y1 + 2.0f * y2 - 0.5f * y3;
        const float c3 = 0.5f * (y3 - y0) + 1.5f * (y1 - y2);
        return ((c3 * f + c2) * f + c1) * f + y1;
    }

    static inline float readFast (const float* __restrict t, double p) noexcept
    {
        const double x = p * (double) kSize;
        const int i = std::min ((int) x, kSize - 1);
        return readFast (t, i, (float) (x - (double) i));
    }

    /** 4-point cubic Hermite (Catmull-Rom) lookup with bidirectional [0, 1) phase wrapping. */
    float read (int frame, int mip, double phase) const noexcept
    {
        frame = std::clamp (frame, 0, nFrames - 1);
        mip   = std::clamp (mip, 0, kMips - 1);
        return readFast (table (frame, mip), wrapPhase01 (phase));
    }

    float read (int frame, int mip, float phase) const noexcept
    {
        return read (frame, mip, (double) phase);
    }

    /** Continuous morph position 0..1 across all frames (computes index & fraction once for both frames). */
    float readMorph (float morph, int mip, double phase) const noexcept
    {
        mip = std::clamp (mip, 0, kMips - 1);
        const double p = (phase >= 0.0 && phase < 1.0) ? phase : wrapPhase01 (phase);
        const double x = p * (double) kSize;
        const int i = std::min ((int) x, kSize - 1);
        const float frac = (float) (x - (double) i);
        if (nFrames < 2) return readFast (table (0, mip), i, frac);
        const float pos = clamp01 (morph) * (float) (nFrames - 1);
        const int a = std::min ((int) pos, nFrames - 2);
        const float mf = pos - (float) a;
        const float ya = readFast (table (a, mip), i, frac);
        const float yb = readFast (table (a + 1, mip), i, frac);
        return ya + mf * (yb - ya);
    }

    /** Pre-resolved table pointers for zero-overhead per-sample Hermite morph+mip reads inside a sub-block. */
    struct ResolvedSlice
    {
        const float* hiA = nullptr;
        const float* hiB = nullptr;
        const float* loA = nullptr;
        const float* loB = nullptr;
        float mf = 0.0f;
        float wLower = 0.0f;
        bool hasMorph = false;
        bool hasLower = false;

        // The two warp knees always fall on knots. The slope uses guard
        // samples, with the same morph and mip blend as a full table read.
        inline float slope (int i) const noexcept
        {
            auto knot = [&] (int j)
            {
                float hi = hiA[j];
                if (hasMorph) hi += mf * (hiB[j] - hi);
                if (!hasLower) return hi;
                float lo = loA[j];
                if (hasMorph) lo += mf * (loB[j] - lo);
                return hi + wLower * (lo - hi);
            };
            return (knot (i+1) - knot (i-1)) * (0.5f * (float) kSize);
        }

        [[gnu::always_inline]] inline float eval (double phase) const noexcept
        {
            const double p = (phase >= 0.0 && phase < 1.0) ? phase : wrapPhase01 (phase);
            const double x = p * (double) kSize;
            const int i = std::min ((int) x, kSize - 1);
            const float f = (float) (x - (double) i);
            const float f2 = f * f, f3 = f2 * f;
            const float w0 = -0.5f * f + f2 - 0.5f * f3;
            const float w1 =  1.0f - 2.5f * f2 + 1.5f * f3;
            const float w2 =  0.5f * f + 2.0f * f2 - 1.5f * f3;
            const float w3 = -0.5f * f2 + 0.5f * f3;
#if defined(__clang__) && defined(__aarch64__)
            // Each frame has a left guard and two right guards, so a four-tap
            // interpolator always fits in one unaligned NEON load.
            using Taps = float __attribute__((ext_vector_type(4)));
            auto taps = [i] (const float* t)
            {
                Taps v;
                std::memcpy (&v, t + i - 1, sizeof (v));
                return v;
            };
            Taps hi = taps (hiA);
            if (hasMorph) hi += mf * (taps (hiB) - hi);
            if (hasLower)
            {
                Taps lo = taps (loA);
                if (hasMorph) lo += mf * (taps (loB) - lo);
                hi += wLower * (lo - hi);
            }
            return w0 * hi[0] + w1 * hi[1] + w2 * hi[2] + w3 * hi[3];
#else
            auto h4 = [i, w0, w1, w2, w3] (const float* __restrict t) noexcept
            {
                return w0 * t[i - 1] + w1 * t[i] + w2 * t[i + 1] + w3 * t[i + 2];
            };
            float yHi = h4 (hiA);
            if (hasMorph) yHi += mf * (h4 (hiB) - yHi);
            if (! hasLower) return yHi;
            float yLo = h4 (loA);
            if (hasMorph) yLo += mf * (h4 (loB) - yLo);
            return yHi + wLower * (yLo - yHi);
#endif
        }
    };

    ResolvedSlice resolveSlice (float morph, int mip, float wLower) const noexcept
    {
        ResolvedSlice s;
        mip = std::clamp (mip, 0, kMips - 1);
        s.hasLower = (wLower > 0.0f && mip > 0);
        s.wLower = wLower;
        if (nFrames < 2)
        {
            s.hiA = table (0, mip);
            if (s.hasLower) s.loA = table (0, mip - 1);
            return s;
        }
        const float pos = clamp01 (morph) * (float) (nFrames - 1);
        const int a = std::min ((int) pos, nFrames - 2);
        s.mf = pos - (float) a;
        s.hasMorph = (s.mf > 1.0e-5f);
        s.hiA = table (a, mip);
        s.hiB = table (a + 1, mip);
        if (s.hasLower) { s.loA = table (a, mip - 1); s.loB = table (a + 1, mip - 1); }
        return s;
    }

    /** Fused cross-frame morph + cross-mip blend: computes phase wrap, index, and Hermite weights once. */
    float readMorphBlend (float morph, int mip, float wLower, double phase) const noexcept
    {
        return resolveSlice (morph, mip, wLower).eval (phase);
    }

    float readMorph (float morph, int mip, float phase) const noexcept
    {
        return readMorph (morph, mip, (double) phase);
    }

    /** One frame's band-limited cycle at one mip level.
        Valid indices: [-1 .. kSize + 1] (guards wrap cyclically for branchless 4-point Hermite reads). */
    const float* table (int frame, int mip) const noexcept
    {
        return data.data() + (size_t) ((frame * kMips + mip) * kStride + 1);
    }

private:
    WavetableBank();                      // the built-in table
    explicit WavetableBank (int frames);  // zeroed storage for an imported one
    int nFrames = kFrames;
    float* table (int frame, int mip) noexcept
    {
        return data.data() + (size_t) ((frame * kMips + mip) * kStride + 1);
    }
    std::vector<float> data;
};

/** 4-point cubic B-spline PolyBLEP residual on t in (-2, 2) (antisymmetric, O(1/f^4) sidelobes). */
inline float polyBlep4 (float t) noexcept
{
    const float a = std::abs (t);
    if (a >= 2.0f) return 0.0f;
    float r;
    if (a < 1.0f)
        r = -0.5f + a * ((2.0f / 3.0f) + a * a * ((-1.0f / 3.0f) + 0.125f * a));
    else
    {
        const float u = 2.0f - a;
        const float u2 = u * u;
        r = -(1.0f / 24.0f) * u2 * u2;
    }
    return t >= 0.0f ? r : -r;
}

/** 4-point cubic B-spline PolyBLAMP residual on t in (-2, 2) (symmetric, C^2 corner rounding, O(1/f^5)). */
inline float polyBlamp4 (float t) noexcept
{
    const float a = std::abs (t);
    if (a >= 2.0f) return 0.0f;
    if (a < 1.0f)
    {
        const float a2 = a * a;
        return (7.0f / 30.0f) - 0.5f * a + (1.0f / 3.0f) * a2 - (1.0f / 12.0f) * a2 * a2 + (1.0f / 40.0f) * a2 * a2 * a;
    }
    const float u = 2.0f - a;
    const float u2 = u * u;
    return (1.0f / 120.0f) * u2 * u2 * u;
}

/** Morphing wavetable oscillator for the 4x-oversampled voice, with phase-warp PWM and Through-Zero FM (TZFM).

    Band-limiting, three layers:
      1. 3 tables/octave FFT mip-maps with cubic Hermite sample interpolation and smooth cross-mip blending.
      2. 4-point PolyBLAMP at the two PWM warp knees (works symmetrically in both directions for TZFM).
      3. Double-precision carrier phase with bidirectional [0, 1) phase wrapping for Through-Zero FM. */
struct WavetableOsc
{
    double phase = 0.0;
    const WavetableBank* bank = &WavetableBank::get();   // built on the message thread when the voice is constructed

    /** Mip pair for a pitch (3 tables/octave): blend (mip - 1) with weight wLower, mip with (1 - wLower). */
    static void mipBlend (float hz, float baseSr, int& mip, float& wLower) noexcept
    {
        const float ratio = (float) WavetableBank::kSize * hz / std::max (baseSr, 1.0f);
        if (ratio <= 1.0f) { mip = 0; wLower = 0.0f; return; }
        const float fMip = (float) WavetableBank::kMipsPerOct * std::log2 (ratio);
        mip = std::clamp ((int) std::ceil (fMip), 1, WavetableBank::kMips - 1);
        wLower = std::clamp ((float) mip - fMip, 0.0f, 1.0f);
    }

    float table (double p, float morph, int mip, float wLower) const noexcept
    {
        return bank->readMorphBlend (morph, mip, wLower, p);
    }

    /** Fast path with pre-resolved WavetableBank::ResolvedSlice (avoids per-sample pointer & clamp math). */
    [[gnu::always_inline]] float processResolved (double dt, const WavetableBank::ResolvedSlice& sl, float pw, double tzfm = 0.0) noexcept
    {
        pw = std::clamp (pw, 0.03f, 0.97f);
        phase += tzfm;
        phase -= std::floor (phase);
        const float phF = (float) phase;
        const float a1 = 0.5f / pw, a2 = 0.5f / (1.0f - pw);
        const double p = phF < pw ? phase * (double) a1 : 0.5 + (phase - (double) pw) * (double) a2;
        float y = sl.eval (p);

        y = correctCorners (sl, y, phF, pw, a1, a2, dt + tzfm);

        phase += dt;
        if (phase >= 1.0) phase -= 1.0;

        return y;
    }

    static inline float correctCorners (const WavetableBank::ResolvedSlice& sl, float y, float phF, float pw,
                                        float a1, float a2, double delta) noexcept
    {
        const float dtAbs = (float) std::clamp (std::abs (delta), 1.0e-7, 0.48);
        if (std::abs (a1 - a2) > 1.0e-3f)
        {
            const float win = 2.0f * dtAbs;
            const float invDt = 1.0f / dtAbs;
            const float dk = phF - pw;
            if (std::abs (dk) < win)
                y += sl.slope (WavetableBank::kSize / 2) * dtAbs * (a2 - a1) * polyBlamp4 (dk * invDt);
            if (phF < win)
                y += sl.slope (0) * dtAbs * (a1 - a2) * polyBlamp4 (phF * invDt);
            else if (phF > 1.0f - win)
                y += sl.slope (0) * dtAbs * (a1 - a2) * polyBlamp4 ((phF - 1.0f) * invDt);
        }

        return y;
    }

#if defined(__aarch64__) && defined(__clang__)
    // Four samples share the same two frames and mip pair. Each load takes
    // the four guarded samples around a different phase position. Blend in
    // register, then transpose once for the four cubic interpolations.
    using Four = float __attribute__((ext_vector_type(4)));
    using Two = double __attribute__((ext_vector_type(2)));
    static inline Four readFour (const WavetableBank::ResolvedSlice& sl, Two p, Two q) noexcept
    {
        p = (p - __builtin_elementwise_floor (p)) * WavetableBank::kSize;
        q = (q - __builtin_elementwise_floor (q)) * WavetableBank::kSize;
        const int i0 = (int) p[0], i1 = (int) p[1], i2 = (int) q[0], i3 = (int) q[1];
        auto blend = [&] (int i)
        {
            auto load = [i] (const float* data)
            {
                Four v;
                std::memcpy (&v, data + i - 1, sizeof (v));
                return v;
            };
            Four hi = load (sl.hiA);
            if (sl.hasMorph) hi += sl.mf * (load (sl.hiB) - hi);
            if (sl.hasLower)
            {
                Four lo = load (sl.loA);
                if (sl.hasMorph) lo += sl.mf * (load (sl.loB) - lo);
                hi += sl.wLower * (lo - hi);
            }
            return hi;
        };
        const Four a = blend (i0), b = blend (i1), c = blend (i2), d = blend (i3);
        const Four ab0 = __builtin_shufflevector (a,b,0,4,1,5);
        const Four ab1 = __builtin_shufflevector (a,b,2,6,3,7);
        const Four cd0 = __builtin_shufflevector (c,d,0,4,1,5);
        const Four cd1 = __builtin_shufflevector (c,d,2,6,3,7);
        const Four y0 = __builtin_shufflevector (ab0,cd0,0,1,4,5);
        const Four y1 = __builtin_shufflevector (ab0,cd0,2,3,6,7);
        const Four y2 = __builtin_shufflevector (ab1,cd1,0,1,4,5);
        const Four y3 = __builtin_shufflevector (ab1,cd1,2,3,6,7);
        p -= __builtin_elementwise_floor (p);
        q -= __builtin_elementwise_floor (q);
        const Four f { (float) p[0], (float) p[1], (float) q[0], (float) q[1] };
        const Four f2 = f * f, f3 = f2 * f;
        return (-0.5f * f + f2 - 0.5f * f3) * y0 + (1.0f - 2.5f * f2 + 1.5f * f3) * y1
             + (0.5f * f + 2.0f * f2 - 1.5f * f3) * y2 + (-0.5f * f2 + 0.5f * f3) * y3;
    }

    void renderRun (double dt, const WavetableBank::ResolvedSlice& sl, const float* __restrict widths,
                    const double* __restrict fm, float* __restrict out, int n) noexcept
    {
        int i = 0;
        double p = phase;
        for (; i + 4 <= n; i += 4)
        {
            Four pw;
            std::memcpy (&pw, widths + i, sizeof (pw));
            pw = __builtin_elementwise_min (__builtin_elementwise_max (pw, Four (0.03f)), Four (0.97f));
            const Four a1 = 0.5f / pw, a2 = 0.5f / (1.0f - pw);
            const double p0 = p + fm[i];
            const double p1 = p0 + (fm[i+1] + dt);
            const double p2 = p1 + (fm[i+2] + dt);
            const double p3 = p2 + (fm[i+3] + dt);
            p = p3 + dt;
            Two u { p0, p1 }, v { p2, p3 };
            u -= __builtin_elementwise_floor (u);
            v -= __builtin_elementwise_floor (v);
            const Four ph { (float) u[0], (float) u[1], (float) v[0], (float) v[1] };
            const auto left = ph < pw;
            const Four slope = left ? a1 : a2;
            const Four offset = left ? Four (0.0f) : pw;
            const Four add = left ? Four (0.0f) : Four (0.5f);
            auto warp = [&] (Two t, int j)
            {
                return (t - Two { offset[j], offset[j+1] }) * Two { slope[j], slope[j+1] } + Two { add[j], add[j+1] };
            };
            Four y = readFour (sl, warp (u, 0), warp (v, 2));
            const Four width { (float) (dt + fm[i]), (float) (dt + fm[i+1]), (float) (dt + fm[i+2]), (float) (dt + fm[i+3]) };
            const Four dist = __builtin_elementwise_min (__builtin_elementwise_abs (ph - pw), __builtin_elementwise_min (ph, 1.0f - ph));
            if (__builtin_reduce_or (dist < 2.0f * __builtin_elementwise_max (Four (1.e-7f), __builtin_elementwise_abs (width))))
                for (int j = 0; j < 4; ++j)
                    y[j] = correctCorners (sl, y[j], ph[j], pw[j], a1[j], a2[j], dt + fm[i+j]);
            std::memcpy (out + i, &y, sizeof (y));
        }
        phase = p - std::floor (p);
        for (; i < n; ++i) out[i] = processResolved (dt, sl, widths[i], fm[i]);
    }
#endif

    /** dt = carrier cycles per oversampled sample;
        tzfm = signed through-zero instantaneous phase delta in cycles/sample (may drive dt + tzfm < 0);
        pm = optional post-warp phase offset in cycles. */
    float process (double dt, int mip, float wLower, float morph, float pw, double tzfm = 0.0, double pm = 0.0) noexcept
    {
        dt = std::clamp (dt, 1.0e-7, 0.48);
        pw = std::clamp (pw, 0.03f, 0.97f);

        // Apply Through-Zero FM step before reading so constant-beta TZFM matches exact analytical Bessel phase
        if (tzfm != 0.0)
        {
            phase += tzfm;
            if (phase >= 1.0) { phase -= 1.0; if (phase >= 1.0) phase = wrapPhase01 (phase); }
            else if (phase < 0.0) { phase += 1.0; if (phase < 0.0) phase = wrapPhase01 (phase); }
        }

        const float phF = (float) phase;
        const float a1 = 0.5f / pw, a2 = 0.5f / (1.0f - pw);   // phase-map slopes either side of the knee
        double p = phF < pw ? phase * (double) a1 : 0.5 + (phase - (double) pw) * (double) a2;
        if (pm != 0.0) p = wrapPhase01 (p + pm);
        float y = table (p, morph, mip, wLower);

        // 4-point PolyBLAMP at PWM warp knees (invariant to phase-direction reversal under TZFM)
        const float dtAbs = (float) std::clamp (std::abs (dt + tzfm), 1.0e-7, 0.48);
        if (std::abs (a1 - a2) > 1.0e-3f)
        {
            const double pmOff = pm;
            auto slope = [&] (double at)   // dT/dp at the knee, central difference
            {
                constexpr double h = 1.0 / (double) WavetableBank::kSize;
                const double center = pmOff != 0.0 ? wrapPhase01 (at + pmOff) : at;
                return (table (center + h, morph, mip, wLower) - table (center - h, morph, mip, wLower)) * (0.5f * (float) WavetableBank::kSize);
            };
            const float win = 2.0f * dtAbs;
            const float invDt = 1.0f / dtAbs;
            const float dk = phF - pw;   // knee: slope a1 -> a2
            if (std::abs (dk) < win)
                y += slope (0.5) * dtAbs * (a2 - a1) * polyBlamp4 (dk * invDt);
            if (phF < win)
                y += slope (0.0) * dtAbs * (a1 - a2) * polyBlamp4 (phF * invDt);
            else if (phF > 1.0f - win)
                y += slope (0.0) * dtAbs * (a1 - a2) * polyBlamp4 ((phF - 1.0f) * invDt);
        }

        phase += dt;
        if (phase >= 1.0) phase -= 1.0;
        if (phase < 0.0 || phase >= 1.0) phase = wrapPhase01 (phase);
        return y;
    }
};
} // namespace vessel::dsp
