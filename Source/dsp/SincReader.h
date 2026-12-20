#pragma once
#include "Common.h"

namespace vessel::dsp
{
// Symmetric interpolation for delayed material only. The heads already trail
// the write cursor by more than half a kernel. No extra host latency.
class SincReader
{
public:
    static constexpr int taps = 48, phases = 256, bands = 13;
    using Kernel = std::array<float, taps>;
    using PhaseBank = std::array<Kernel, phases + 1>;

    // Construct once during processor construction, never on first note.
    static const SincReader& shared()
    {
        static const SincReader instance;
        return instance;
    }

    // At upward transpositions, select the next narrower two-semitone
    // band. Rate and kernel remain fixed for the life of each grain.
    const PhaseBank& forPitch (float semitones) const noexcept
    {
        return kernels[(size_t) std::clamp ((int) std::ceil (0.5f * semitones), 0, bands - 1)];
    }

    static void stereo (const PhaseBank& bank, const DelayLine& l, const DelayLine& r,
                        double pos, float& left, float& right) noexcept
    {
        const double floorPos = std::floor (pos);
        const float phase = (float) ((pos - floorPos) * phases);
        const int p = std::min ((int) phase, phases - 1);
        const float frac = phase - (float) p;
        const auto& a = bank[(size_t) p];
        const auto& b = bank[(size_t) p + 1];
        const int start = ((int) floorPos - (taps / 2 - 1)) & l.mask;
        float yl = 0.0f, yr = 0.0f;
        for (int i = 0; i < taps; ++i)
        {
            const size_t j = (size_t) ((start + i) & l.mask);
            const float k = a[(size_t) i] + frac * (b[(size_t) i] - a[(size_t) i]);
            yl += l.buf[j] * k;
            yr += r.buf[j] * k;
        }
        left = yl;
        right = yr;
    }

private:
    SincReader()
    {
        for (int band = 0; band < bands; ++band)
        {
            const double width = band == 0 ? 1.0 : std::exp2 (-band / 6.0) * 0.91;
            for (int p = 0; p <= phases; ++p)
            {
                auto& kernel = kernels[(size_t) band][(size_t) p];
                double sum = 0.0;
                for (int i = 0; i < taps; ++i)
                {
                    const double x = i - (taps / 2 - 1) - (double) p / phases;
                    const double w = kTwoPiD * x / taps;
                    const double window = 0.35875 + 0.48829 * std::cos (w)
                                        + 0.14128 * std::cos (2 * w) + 0.01168 * std::cos (3 * w);
                    const double sinc = x == 0.0 ? width : std::sin (kPiD * width * x) / (kPiD * x);
                    kernel[(size_t) i] = (float) (window * sinc);
                    sum += window * sinc;
                }
                for (auto& k : kernel) k = (float) (k / sum);
            }
        }
    }
    std::array<PhaseBank, bands> kernels {};
};
} // namespace vessel::dsp
