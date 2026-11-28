#pragma once

#include <juce_gui_basics/juce_gui_basics.h>
#include "Reliquary.h"

class VesselProcessor;

namespace vessel::ui
{
struct HoverInfo
{
    juce::String title;
    juce::String body;
    juce::String hint;

    bool isEmpty() const noexcept { return title.isEmpty() && body.isEmpty(); }
    bool operator== (const HoverInfo& o) const noexcept { return title == o.title && body == o.body && hint == o.hint; }
    bool operator!= (const HoverInfo& o) const noexcept { return ! (*this == o); }
};

/** Implemented by UI controls and panels that expose contextual hover descriptions. */
struct HoverInfoSource
{
    virtual ~HoverInfoSource() = default;
    virtual HoverInfo hoverInfoAt (juce::Point<int> localPos) const = 0;
};

/** Contextual descriptions for every VESSEL parameter, module column, and stage. */
HoverInfo describeParam (const VesselProcessor* proc, int pid);
HoverInfo describeModule (const juce::String& moduleTitle);
HoverInfo describeStage (int stageIndex);

/** Persisted user preference for hover info popups (message thread only). */
bool loadHoverInfoPref();
void saveHoverInfoPref (bool enabled);

/** Floating Reliquary hover-info card rendered inside the editor's logical canvas. */
class InfoPopup : public juce::Component
{
public:
    InfoPopup();

    void setEnabled (bool shouldEnable);
    bool isInfoEnabled() const noexcept { return enabled; }

    /** Called on the editor's 30 Hz timer with the resolved target under the mouse (logical canvas coords). */
    void updateHover (const HoverInfo& info, juce::Point<int> canvasPos, juce::Rectangle<int> canvasBounds, bool suppress);
    void hideNow();

    void paint (juce::Graphics&) override;

private:
    void layoutFor (const HoverInfo& info, juce::Point<int> canvasPos, juce::Rectangle<int> canvasBounds);

    bool enabled = true;
    bool showing = false;
    float alpha = 0.0f;
    double hoverSinceMs = 0.0;
    double lastShownMs = 0.0;
    HoverInfo pending;
    HoverInfo shown;
    juce::Point<int> pendingPos;

    juce::TextLayout bodyLayout;
    float cardWidth = 264.0f;
    float titleH = 18.0f;
    float bodyH = 24.0f;
    float hintH = 0.0f;
};
} // namespace vessel::ui
