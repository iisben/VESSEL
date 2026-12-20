cmake_minimum_required(VERSION 3.22)

project(VESSEL VERSION 2.1.5 LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
set(CMAKE_OSX_DEPLOYMENT_TARGET "11.0" CACHE STRING "Minimum macOS version")

# Point this at a local JUCE checkout to skip the download, e.g.
#   cmake -B build -DVESSEL_JUCE_PATH=$HOME/Documents/JUCE
set(VESSEL_JUCE_PATH "" CACHE PATH "Local JUCE checkout (empty = download JUCE 8.0.9)")
if(VESSEL_JUCE_PATH)
  add_subdirectory(${VESSEL_JUCE_PATH} ${CMAKE_BINARY_DIR}/JUCE)
else()
  include(FetchContent)
  FetchContent_Declare(JUCE
    GIT_REPOSITORY https://github.com/juce-framework/JUCE.git
    GIT_TAG 8.0.9
    GIT_SHALLOW ON)
  FetchContent_MakeAvailable(JUCE)
endif()

set(VESSEL_FORMATS VST3 Standalone)
if(APPLE)
  list(APPEND VESSEL_FORMATS AU)
endif()

juce_add_plugin(Vessel
  COMPANY_NAME                "iisben"
  COMPANY_WEBSITE             "https://github.com/iisben/VESSEL"
  BUNDLE_ID                   "audio.vessel.vessel"
  PLUGIN_MANUFACTURER_CODE    Vsla
  PLUGIN_CODE                 Vssl
  FORMATS                     ${VESSEL_FORMATS}
  PRODUCT_NAME                "VESSEL"
  IS_SYNTH                    TRUE
  NEEDS_MIDI_INPUT            TRUE
  NEEDS_MIDI_OUTPUT           FALSE
  IS_MIDI_EFFECT              FALSE
  EDITOR_WANTS_KEYBOARD_FOCUS TRUE
  COPY_PLUGIN_AFTER_BUILD     FALSE
  VST3_CATEGORIES             Instrument Synth Fx
  AU_MAIN_TYPE                kAudioUnitType_MusicDevice)

# JUCE's AU bundle comes out with only the linker's ad-hoc signature on its binary, which `codesign -v` rejects for
# the bundle. Seal the whole bundle ad hoc (the VST3 already is); release builds re-sign with a real identity.
if(APPLE AND TARGET Vessel_AU)
  add_custom_command(TARGET Vessel_AU POST_BUILD
    COMMAND codesign --force --sign - "$<TARGET_BUNDLE_DIR:Vessel_AU>"
    COMMENT "Ad-hoc signing the AU bundle"
    VERBATIM)
endif()

# Factory preset bank, compiled in (built from tools/presets)
juce_add_binary_data(VesselData SOURCES
  Presets/FactoryBank.xml)
set_target_properties(VesselData PROPERTIES POSITION_INDEPENDENT_CODE TRUE)

target_sources(Vessel PRIVATE
  Source/Parameters.cpp
  Source/Presets.cpp
  Source/PluginProcessor.cpp
  Source/PluginEditor.cpp
  Source/dsp/Wavetable.cpp
  Source/dsp/Tables.cpp
  Source/ui/Reliquary.cpp
  Source/ui/Controls.cpp
  Source/ui/Backdrop.cpp
  Source/ui/Panels.cpp
  Source/ui/Routing.cpp
  Source/ui/InfoCatalog.cpp)

target_include_directories(Vessel PRIVATE Source)

target_compile_definitions(Vessel PUBLIC
  JUCE_WEB_BROWSER=0
  JUCE_USE_CURL=0
  JUCE_VST3_CAN_REPLACE_VST2=0)

if(WIN32)
  target_compile_definitions(Vessel PUBLIC NOMINMAX WIN32_LEAN_AND_MEAN)
endif()
if(MSVC)
  target_compile_options(Vessel PRIVATE /utf-8 /bigobj)
  target_compile_options(VesselData PRIVATE /utf-8 /bigobj)
endif()

target_link_libraries(Vessel
  PRIVATE
    VesselData
    juce::juce_audio_utils
    juce::juce_dsp
    juce::juce_opengl
  PUBLIC
    juce::juce_recommended_config_flags
    juce::juce_recommended_lto_flags
    juce::juce_recommended_warning_flags)

# Custom Standalone app: disables default mic input (0 in / 2 out) and auto-opens all MIDI input devices
if(TARGET Vessel_Standalone)
  target_sources(Vessel_Standalone PRIVATE Source/StandaloneApp.cpp)
  target_compile_definitions(Vessel_Standalone PRIVATE JUCE_USE_CUSTOM_PLUGIN_STANDALONE_APP=1)
  if(MSVC)
    target_compile_options(Vessel_Standalone PRIVATE /utf-8)
  endif()
endif()

# Wavetables (CC0, 16-bit FLAC): copied into each bundle's Contents/Resources/Wavetables
foreach(fmt VST3 AU Standalone)
  if(TARGET Vessel_${fmt})
    juce_add_bundle_resources_directory(Vessel_${fmt} Wavetables)
    juce_add_bundle_resources_directory(Vessel_${fmt} Notices)
  endif()
endforeach()

# juce_add_bundle_resources_directory only works on Apple. On Windows/Linux copy Wavetables beside targets.
if(WIN32 OR (UNIX AND NOT APPLE))
  if(TARGET Vessel_VST3)
    add_custom_command(TARGET Vessel_VST3 POST_BUILD
      COMMAND ${CMAKE_COMMAND} -E copy_directory "${CMAKE_SOURCE_DIR}/Wavetables" "$<TARGET_FILE_DIR:Vessel_VST3>/../Resources/Wavetables"
      COMMAND ${CMAKE_COMMAND} -E copy_directory "${CMAKE_SOURCE_DIR}/Notices" "$<TARGET_FILE_DIR:Vessel_VST3>/../Resources/Notices"
      VERBATIM)
  endif()
  if(TARGET Vessel_Standalone)
    # The cross-platform release archives carry this resource directory with the executable.
    add_custom_command(TARGET Vessel_Standalone POST_BUILD
      COMMAND ${CMAKE_COMMAND} -E copy_directory "${CMAKE_SOURCE_DIR}/Wavetables" "$<TARGET_FILE_DIR:Vessel_Standalone>/Wavetables"
      COMMAND ${CMAKE_COMMAND} -E copy_directory "${CMAKE_SOURCE_DIR}/Notices" "$<TARGET_FILE_DIR:Vessel_Standalone>/Wavetables/Notices"
      VERBATIM)
  endif()
endif()

# Offline render + UI snapshot harness (not shipped):  cmake -B build -DVESSEL_BUILD_CHECK=ON
option(VESSEL_BUILD_CHECK "Build the VesselCheck offline test tool" OFF)
if(VESSEL_BUILD_CHECK)
  add_executable(VesselCheck tools/VesselCheck.cpp)
  target_link_libraries(VesselCheck PRIVATE Vessel)
  target_include_directories(VesselCheck PRIVATE Source $<TARGET_PROPERTY:Vessel,INCLUDE_DIRECTORIES>)
  target_compile_definitions(VesselCheck PRIVATE $<TARGET_PROPERTY:Vessel,COMPILE_DEFINITIONS> VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables")

  # Objective DSP measurements (zipper, toggles, aliasing, per-stage CPU):  VesselLab [all|zipper|toggles|alias|cpu]
  add_executable(VesselLab tools/VesselLab.cpp)
  target_link_libraries(VesselLab PRIVATE Vessel)
  target_include_directories(VesselLab PRIVATE Source $<TARGET_PROPERTY:Vessel,INCLUDE_DIRECTORIES>)
  target_compile_definitions(VesselLab PRIVATE $<TARGET_PROPERTY:Vessel,COMPILE_DEFINITIONS> VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables")

  # Loads the built .vst3 as a host would:  HostProbe path/to/VESSEL.vst3
  juce_add_console_app(HostProbe PRODUCT_NAME "HostProbe")
  target_sources(HostProbe PRIVATE tools/HostProbe.cpp)
  target_compile_definitions(HostProbe PRIVATE JUCE_PLUGINHOST_VST3=1 JUCE_WEB_BROWSER=0 JUCE_USE_CURL=0)
  if(WIN32)
    target_compile_definitions(HostProbe PRIVATE NOMINMAX WIN32_LEAN_AND_MEAN)
  endif()
  target_link_libraries(HostProbe PRIVATE juce::juce_audio_utils juce::juce_audio_processors
                        juce::juce_recommended_config_flags juce::juce_recommended_lto_flags)
endif()

# Command-line DSP tests (no GUI, OpenGL or audio device needed)
option(VESSEL_BUILD_QA "Build the Vessel2QA DSP test tool" ON)
if(VESSEL_BUILD_QA)
  juce_add_console_app(Vessel2QA PRODUCT_NAME "Vessel2QA")
  target_sources(Vessel2QA PRIVATE
    tools/Vessel2QA.cpp
    Source/Parameters.cpp
    Source/Presets.cpp
    Source/PluginProcessor.cpp
    Source/dsp/Wavetable.cpp
    Source/dsp/Tables.cpp)
  target_include_directories(Vessel2QA PRIVATE Source)
  target_compile_definitions(Vessel2QA PRIVATE
    VESSEL_HEADLESS=1
    VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables"
    VESSEL_V1_BANK="${CMAKE_SOURCE_DIR}/Presets/Archive/2026-11-30-original-banks/FactoryBank.xml"
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0
    JUCE_USE_FLAC=1)
  if(WIN32)
    target_compile_definitions(Vessel2QA PRIVATE NOMINMAX WIN32_LEAN_AND_MEAN)
  endif()
  if(MSVC)
    target_compile_options(Vessel2QA PRIVATE /utf-8 /bigobj)
  endif()
  target_link_libraries(Vessel2QA PRIVATE
    VesselData
    juce::juce_audio_processors
    juce::juce_audio_formats
    juce::juce_dsp
    juce::juce_recommended_config_flags
    juce::juce_recommended_lto_flags
    juce::juce_recommended_warning_flags)

  # Offline render + analysis of the whole engine (aliasing, gain staging, zipper, clicks, DC):  VesselAudit --out build/audit
  juce_add_console_app(VesselAudit PRODUCT_NAME "VesselAudit")
  target_sources(VesselAudit PRIVATE
    tools/VesselAudit.cpp
    Source/Parameters.cpp
    Source/Presets.cpp
    Source/PluginProcessor.cpp
    Source/dsp/Wavetable.cpp
    Source/dsp/Tables.cpp)
  target_include_directories(VesselAudit PRIVATE Source)
  target_compile_definitions(VesselAudit PRIVATE
    VESSEL_HEADLESS=1
    VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables"
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0
    JUCE_USE_FLAC=1)
  target_link_libraries(VesselAudit PRIVATE
    VesselData
    juce::juce_audio_processors
    juce::juce_audio_formats
    juce::juce_dsp
    juce::juce_recommended_config_flags
    juce::juce_recommended_lto_flags
    juce::juce_recommended_warning_flags)

  # Batch preset renderer for the bank authoring scripts:  tools/presets/bench.py
  juce_add_console_app(PresetBench PRODUCT_NAME "PresetBench")
  target_sources(PresetBench PRIVATE
    tools/PresetBench.cpp
    Source/Parameters.cpp
    Source/Presets.cpp
    Source/PluginProcessor.cpp
    Source/dsp/Wavetable.cpp
    Source/dsp/Tables.cpp)
  target_include_directories(PresetBench PRIVATE Source)
  target_compile_definitions(PresetBench PRIVATE
    VESSEL_HEADLESS=1
    VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables"
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0
    JUCE_USE_FLAC=1)
  target_link_libraries(PresetBench PRIVATE
    VesselData
    juce::juce_audio_processors
    juce::juce_audio_formats
    juce::juce_dsp
    juce::juce_recommended_config_flags
    juce::juce_recommended_lto_flags
    juce::juce_recommended_warning_flags)

  # Factory preset checks, with optional 24-bit WAV auditions
  juce_add_console_app(Vessel2PresetQA PRODUCT_NAME "Vessel2PresetQA")
  target_sources(Vessel2PresetQA PRIVATE
    tools/Vessel2PresetQA.cpp
    Source/Parameters.cpp
    Source/Presets.cpp
    Source/PluginProcessor.cpp
    Source/dsp/Wavetable.cpp
    Source/dsp/Tables.cpp)
  target_include_directories(Vessel2PresetQA PRIVATE Source)
  target_compile_definitions(Vessel2PresetQA PRIVATE
    VESSEL_HEADLESS=1
    VESSEL_TABLES_DIR="${CMAKE_SOURCE_DIR}/Wavetables"
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0
    JUCE_USE_FLAC=1)
  if(WIN32)
    target_compile_definitions(Vessel2PresetQA PRIVATE NOMINMAX WIN32_LEAN_AND_MEAN)
  endif()
  if(MSVC)
    target_compile_options(Vessel2PresetQA PRIVATE /utf-8 /bigobj)
  endif()
  target_link_libraries(Vessel2PresetQA PRIVATE
    VesselData
    juce::juce_audio_processors
    juce::juce_audio_formats
    juce::juce_dsp
    juce::juce_recommended_config_flags
    juce::juce_recommended_lto_flags
    juce::juce_recommended_warning_flags)
endif()
