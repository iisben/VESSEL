#include "PluginEditor.h"

using namespace vessel::ui;

VesselEditor::VesselEditor (VesselProcessor& p)
    : AudioProcessorEditor (p), proc (p)
{
    setLookAndFeel (&laf);
    setOpaque (true);

    header = std::make_unique<Header> (proc);
    spine  = std::make_unique<Spine> (proc, registry);
    for (int i = 0; i < (int) pages.size(); ++i) pages[(size_t) i] = buildStage (i, proc, registry);
    rail = std::make_unique<MasterRail> (proc, registry);
    mod  = std::make_unique<ModPanel> (proc, registry);

    addAndMakeVisible (canvas);
    canvas.setInterceptsMouseClicks (false, true);
    for (juce::Component* c : { (juce::Component*) header.get(), (juce::Component*) spine.get(), (juce::Component*) rail.get(), (juce::Component*) mod.get() })
        canvas.addAndMakeVisible (c);
    for (auto& pg : pages) canvas.addChildComponent (*pg);

    browser = std::make_unique<PresetBrowser> (proc);
    canvas.addChildComponent (*browser);
    browser->onClose  = [this] { showBrowser (false); };
    browser->onLoaded = [this] { header->repaint(); };
    header->onBrowse   = [this] { showBrowser (! browser->isVisible()); };
    header->onKeys     = [this] { setQwertyKeys (! qwertyEnabled); };
    header->onDetail   = [this] { showBrowser (false); showStage (stage == 5 ? lastStage : 5); };
    header->onSettings = [this] { openSettingsMenu(); };

    heldKeyNotes.fill (-1);
    qwertyEnabled = proc.isStandaloneApp();
    header->setQwertyState (qwertyEnabled, qwertyOctave);
    setWantsKeyboardFocus (true);

    canvas.addChildComponent (infoPopup);
    infoPopup.setEnabled (vessel::ui::loadHoverInfoPref());

    spine->onSelect = [this] (int s) { showStage (s); };
    showStage (0);

    gl.setRenderer (&backdrop);
    gl.setComponentPaintingEnabled (true);
    gl.setContinuousRepainting (true);
    gl.attachTo (*this);

    setResizable (true, true);
    setResizeLimits (kWidth * 3 / 4, kHeight * 3 / 4, kWidth * 3 / 2, kHeight * 3 / 2);
    if (auto* c = getConstrainer()) c->setFixedAspectRatio ((double) kWidth / (double) kHeight);
    setSize (kDefaultWidth, kDefaultHeight);

    if (qwertyEnabled)
        juce::MessageManager::callAsync ([safe = juce::Component::SafePointer<VesselEditor> (this)] {
            if (safe != nullptr && safe->isShowing()) safe->grabKeyboardFocus();
        });

    startTimerHz (30);
}

VesselEditor::~VesselEditor()
{
    releaseAllQwertyNotes();
    stopTimer();
    juce::PopupMenu::dismissAllActiveMenus();
    gl.detach();
    gl.setRenderer (nullptr);
    setLookAndFeel (nullptr);
}

void VesselEditor::showStage (int s)
{
    stage = juce::jlimit (0, (int) pages.size() - 1, s);
    if (stage != 5) lastStage = stage;
    header->setDetailOpen (stage == 5);
    for (int i = 0; i < (int) pages.size(); ++i) pages[(size_t) i]->setVisible (i == stage);
    spine->setSelected (stage);
}

void VesselEditor::resized()
{
    const float scale = (float) getWidth() / (float) kWidth;
    canvas.setBounds (0, 0, kWidth, kHeight);
    canvas.setTransform (juce::AffineTransform::scale (scale));

    header->setBounds (0, 0, kWidth, 60);
    spine->setBounds (0, 60, 200, kHeight - 60);
    for (auto& pg : pages) pg->setBounds (200, 60, 800, 500);
    mod->setBounds (200, 560, 800, kHeight - 560);
    rail->setBounds (1000, 60, kWidth - 1000, kHeight - 60);
    browser->setBounds (0, 60, kWidth, kHeight - 60);
}

void VesselEditor::showBrowser (bool show)
{
    if (show) { browser->setVisible (true); browser->toFront (false); browser->open(); }
    else browser->setVisible (false);
    header->setBrowserOpen (show);
}

void VesselEditor::routeChanged (vessel::ui::ModSource src, int slot, vessel::ui::routing::Result res, int target)
{
    mod->showRoute (src, slot, res, target);
}

void VesselEditor::routesCleared (int target)
{
    mod->showMessage (juce::String (vessel::spec (target).name) + " has no modulation now");
}

void VesselEditor::setHoverInfoEnabled (bool on)
{
    infoPopup.setEnabled (on);
    vessel::ui::saveHoverInfoPref (on);
}

void VesselEditor::openSettingsMenu()
{
    infoPopup.hideNow();
    header->setSettingsOpen (true);

    juce::PopupMenu m;
    m.setLookAndFeel (&laf);
    // Parameter undo cannot restore a different program's labels, drawn
    // curves or IR. Keep it within the currently edited A/B sound.
    proc.flushUndoState();
    const auto action = proc.undoManager.getUndoDescription();
    const bool parameterEdit = ! action.startsWith ("Load Preset:") && ! action.startsWith ("Switch to ");
    const bool a = proc.activeABSlot() == 0;
    m.addSectionHeader ("Sound");
    m.addItem (5, "Undo edit", proc.canUndo() && parameterEdit);
    m.addItem (6, "Redo edit", proc.canRedo());
    m.addSeparator();
    m.addItem (7, "Compare A", true, a);
    m.addItem (8, "Compare B", true, ! a);
    m.addItem (9, a ? "Copy A to B" : "Copy B to A");
    m.addSeparator();
    m.addSectionHeader ("Settings");
    m.addItem (1, "Hover Info Popups", true, infoPopup.isInfoEnabled());
    m.addSeparator();
    m.addItem (2, "Computer Keyboard Piano (KEYS)", true, qwertyEnabled);
    m.addSeparator();
    m.addItem (4, "Reset Window Size");

    const auto screenArea = header->localAreaToGlobal (header->settingsArea());
    m.showMenuAsync (juce::PopupMenu::Options().withTargetScreenArea (screenArea),
                     [safe = juce::Component::SafePointer<VesselEditor> (this)] (int choice)
    {
        if (safe == nullptr) return;
        safe->header->setSettingsOpen (false);
        if (choice == 1)      safe->setHoverInfoEnabled (! safe->infoPopup.isInfoEnabled());
        else if (choice == 2) safe->setQwertyKeys (! safe->qwertyEnabled);
        else if (choice == 4) safe->setSize (kDefaultWidth, kDefaultHeight);
        else if (choice == 5) safe->proc.undo();
        else if (choice == 6) safe->proc.redo();
        else if (choice == 7 || choice == 8) safe->proc.setActiveABSlot (choice - 7);
        else if (choice == 9)
        {
            if (safe->proc.activeABSlot() == 0) safe->proc.copyAToB();
            else safe->proc.copyBToA();
        }
        safe->header->repaint();
    });
}

void VesselEditor::updateHoverInfo()
{
    if (! infoPopup.isInfoEnabled())
    {
        infoPopup.hideNow();
        return;
    }

    const bool suppress = ! isShowing()
        || juce::ModifierKeys::getCurrentModifiersRealtime().isAnyMouseButtonDown()
        || juce::ModalComponentManager::getInstance()->getNumModalComponents() > 0
        || isDragAndDropActive()
        || textEditorHasFocus();

    if (suppress)
    {
        infoPopup.hideNow();
        return;
    }

    const auto& mouse = juce::Desktop::getInstance().getMainMouseSource();
    auto* under = mouse.getComponentUnderMouse();
    if (under == nullptr || (under != this && ! isParentOf (under)))
    {
        infoPopup.hideNow();
        return;
    }

    const auto screenPos = mouse.getScreenPosition().roundToInt();
    const auto canvasPos = canvas.getLocalPoint (nullptr, screenPos);
    if (! canvas.getLocalBounds().contains (canvasPos))
    {
        infoPopup.hideNow();
        return;
    }

    if (browser->isVisible() && browser->getBounds().contains (canvasPos))
    {
        infoPopup.hideNow();
        return;
    }

    // Walk down visible children under canvasPos, skipping the hover overlay
    juce::Component* deepest = nullptr;
    juce::Component* cur = &canvas;
    juce::Point<int> pt = canvasPos;
    while (cur != nullptr)
    {
        juce::Component* next = nullptr;
        for (int i = cur->getNumChildComponents() - 1; i >= 0; --i)
        {
            auto* ch = cur->getChildComponent (i);
            if (ch == nullptr || ! ch->isVisible() || ch == &infoPopup)
                continue;
            if (ch->getBounds().contains (pt))
            {
                next = ch;
                break;
            }
        }
        if (next == nullptr) break;
        pt = next->getLocalPoint (cur, pt);
        deepest = next;
        cur = next;
    }

    HoverInfo resolved;
    for (juce::Component* c = deepest; c != nullptr && c != &canvas; c = c->getParentComponent())
    {
        if (auto* src = dynamic_cast<const HoverInfoSource*> (c))
        {
            resolved = src->hoverInfoAt (c->getLocalPoint (&canvas, canvasPos));
            if (! resolved.isEmpty()) break;
        }
        if (c->getProperties().contains ("infoTitle"))
        {
            resolved = { c->getProperties()["infoTitle"].toString(),
                         c->getProperties()["infoBody"].toString(),
                         c->getProperties()["infoHint"].toString() };
            if (! resolved.isEmpty()) break;
        }
    }

    infoPopup.updateHover (resolved, canvasPos, canvas.getLocalBounds(), false);
}

namespace
{
struct QwertyNoteKey { int keyCode; int semitone; };
constexpr QwertyNoteKey kQwertyMap[18] {
    { 'A', 0 },  { 'W', 1 },  { 'S', 2 },  { 'E', 3 },  { 'D', 4 },
    { 'F', 5 },  { 'T', 6 },  { 'G', 7 },  { 'Y', 8 },  { 'H', 9 },
    { 'U', 10 }, { 'J', 11 }, { 'K', 12 }, { 'O', 13 }, { 'L', 14 },
    { 'P', 15 }, { ';', 16 }, { '\'', 17 }
};

int qwertyIndexForKey (int code) noexcept
{
    const int upper = (code >= 'a' && code <= 'z') ? (code - 'a' + 'A') : code;
    for (int i = 0; i < 18; ++i)
        if (kQwertyMap[i].keyCode == upper) return i;
    return -1;
}
} // namespace

bool VesselEditor::textEditorHasFocus() const
{
    return dynamic_cast<juce::TextEditor*> (juce::Component::getCurrentlyFocusedComponent()) != nullptr;
}

void VesselEditor::setQwertyKeys (bool on)
{
    if (qwertyEnabled == on) return;
    if (! on) releaseAllQwertyNotes();
    qwertyEnabled = on;
    header->setQwertyState (qwertyEnabled, qwertyOctave);
    if (on) grabKeyboardFocus();
}

void VesselEditor::releaseAllQwertyNotes()
{
    for (int& note : heldKeyNotes)
    {
        if (note >= 0)
        {
            proc.pushVirtualNoteOff (note);
            note = -1;
        }
    }
}

void VesselEditor::syncQwertyKeyStates()
{
    if (! qwertyEnabled || textEditorHasFocus())
        return;

    const auto mods = juce::ModifierKeys::getCurrentModifiersRealtime();
    if (mods.isCommandDown() || mods.isCtrlDown() || mods.isAltDown())
        return;

    const int baseNote = (qwertyOctave + 1) * 12; // C3 = 48
    for (size_t i = 0; i < kQwertyKeys; ++i)
    {
        const bool down = juce::KeyPress::isKeyCurrentlyDown (kQwertyMap[i].keyCode);
        if (down && heldKeyNotes[i] < 0)
        {
            const int midiNote = juce::jlimit (0, 127, baseNote + kQwertyMap[i].semitone);
            heldKeyNotes[i] = midiNote;
            proc.pushVirtualNoteOn (midiNote, qwertyVelocity);
        }
        else if (! down && heldKeyNotes[i] >= 0)
        {
            proc.pushVirtualNoteOff (heldKeyNotes[i]);
            heldKeyNotes[i] = -1;
        }
    }
}

bool VesselEditor::keyStateChanged (bool)
{
    if (! qwertyEnabled || textEditorHasFocus())
        return false;
    syncQwertyKeyStates();
    return true;
}

bool VesselEditor::keyPressed (const juce::KeyPress& key)
{
    if (! qwertyEnabled || textEditorHasFocus())
        return false;

    const auto mods = key.getModifiers();
    if (mods.isCommandDown() || mods.isCtrlDown() || mods.isAltDown())
        return false;

    const int code = key.getKeyCode();
    const int upper = (code >= 'a' && code <= 'z') ? (code - 'a' + 'A') : code;
    if (upper == 'Z')
    {
        qwertyOctave = juce::jlimit (0, 6, qwertyOctave - 1);
        header->setQwertyState (qwertyEnabled, qwertyOctave);
        return true;
    }
    if (upper == 'X')
    {
        qwertyOctave = juce::jlimit (0, 6, qwertyOctave + 1);
        header->setQwertyState (qwertyEnabled, qwertyOctave);
        return true;
    }
    if (upper == 'C')
    {
        qwertyVelocity = juce::jlimit (0.35f, 1.0f, qwertyVelocity - 0.12f);
        return true;
    }
    if (upper == 'V')
    {
        qwertyVelocity = juce::jlimit (0.35f, 1.0f, qwertyVelocity + 0.12f);
        return true;
    }
    if (qwertyIndexForKey (code) >= 0)
    {
        syncQwertyKeyStates();
        return true;
    }
    return false;
}

void VesselEditor::focusLost (FocusChangeType)
{
    releaseAllQwertyNotes();
}

void VesselEditor::setDropPreview (bool on)
{
    for (auto* s : registry.sliders) s->setDropCandidate (on && vessel::ui::routing::isDestination (s->pid));
}

void VesselEditor::dragOperationStarted (const juce::DragAndDropTarget::SourceDetails& d)
{
    vessel::ui::ModSource src;
    if (! vessel::ui::ModSource::fromDragId (d.description, src)) return;
    setDropPreview (true);
    mod->showMessage ("Drop " + src.displayName (proc) + " on any ringed control");
}

void VesselEditor::dragOperationEnded (const juce::DragAndDropTarget::SourceDetails&)
{
    setDropPreview (false);
}

void VesselEditor::paint (juce::Graphics& g)
{
    // When OpenGL is running, the shader has already drawn the ground; draw nothing so it shows through.
    if (backdrop.isAlive()) return;

    // Software fallback: a static rendition of the ink
    g.fillAll (ink::voidc);
    const auto b = getLocalBounds().toFloat();
    juce::ColourGradient pool (ink::violet.withAlpha (0.10f), b.getWidth() * 0.35f, b.getHeight() * 0.8f,
                               ink::violet.withAlpha (0.0f), b.getWidth() * 0.9f, b.getHeight() * 0.1f, true);
    g.setGradientFill (pool);
    g.fillAll();
}

void VesselEditor::timerCallback()
{
    const auto& t = proc.telemetry;
    backdrop.setEnergy (t.rms.load (std::memory_order_relaxed));
    backdrop.setPerformanceState (t.keyPulseSeq.load (std::memory_order_acquire),
                                  t.keyPulseVel.load (std::memory_order_relaxed),
                                  t.keyNoteNorm.load (std::memory_order_relaxed),
                                  t.keyHold.load (std::memory_order_relaxed),
                                  t.heldCount.load (std::memory_order_relaxed),
                                  t.polyTouch.load (std::memory_order_relaxed));

    const bool alive = backdrop.isAlive();
    if (alive != glWasAlive) { glWasAlive = alive; setOpaque (! alive); repaint(); }

    for (auto* s : registry.sliders)
        s->setModulation (t.modOffset[(size_t) s->pid].load (std::memory_order_relaxed));

    header->repaint (header->getWidth() - 520, 0, 520, header->getHeight());
    spine->repaint (0, 0, spine->getWidth(), Spine::kTop + 5 * Spine::kStageH);
    pages[(size_t) stage]->refresh();
    rail->refresh();
    mod->refresh();
    updateHoverInfo();
}
