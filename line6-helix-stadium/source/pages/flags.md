# Flags
*Flags* are events that take place at a certain time during song playback---very similar to commands in the Command Center menu, except they take place automatically. A song could have just two flags (Start and End) for casual jamming with your favorite commercial tracks---or hundreds of flags, collectively automating your band or solo acts's entire live show.
Examples include:
* Selecting a specific preset at the beginning of a song (Start flag)
* Switching to a different snapshot when the chorus kicks in (Preset/Snapshot or any Marker flag)
* Reordering sections of a song on the fly and/or choosing which section comes next (Marker flags)
* Engaging looper functions---record the guitar during the first verse and then play it back for the second verse, where you can harmonize with it (Looper flags)
* Displaying the Tuner at the end of a song to start the next one and then exiting the Tuner once the next song begins (Utility \> Tuner On, Tuner Off flags)
* Changing the preset in an external MIDI-equipped pedal, keyboard, synth, or standalone softsynth/guitar processing software (MIDI \> Bank/Prog flags)
* Synchronizing Powerpoint or Keynote slides to the music (Hotkey flags)
* Controlling a MIDI-equipped lighting console or MIDI-to-DMX converter (MIDI \> CC flags)
* Controlling video playback or lighting software (Hotkey flags)
## Song Flag Automation
Starting with Stadium Firmware version 1.3, several flag command types now behave as true automation. Showcase keeps track of your position in the song and automatically recalls the Preset, Snapshot, Ext Amp channel, MIDI PC/CC, Hotkey command, tempo, or screen, based on preceding flag(s), even if the playhead does not pass the flag's location. This means you can jump to any part of the song and the correct sounds and settings will appear at the right time, no matter where the flags are placed.
| **Flag Type**
| **Description**
| **Start**
| Every song has one Start flag at the very beginning that determines the song's initial time signature and tempo. The Start flag also has the ability to recall a specific preset and snapshot.
| **End**
| Every song has one End flag at the very end that determines the song's end location, fade out length (if any), and playback behavior for when the song ends. Moving its location trims the end time of the song.
| **Marker**
| Used to jump to various locations in a song and for rearranging your song on the fly during performance. The flag top on the Song screen displays a small yellow pause icon when its Pause at Marker is set to "On". As with Start flags, Marker flags can recall a specific preset and snapshot. Marker flags, when renamed, will display their name on the Song screen's ruler for reference.
| **Cycle**
| Cycles a section of the song for repeated jamming. Cycle Start and End points can also be entered in real time by pressing Transport mode's Cycle footswitch.
| **Preset/Snap**
| Used to automatically switch presets and/or snapshots during a song. Note that Start flags and Markers can also recall presets and/or snapshots, so these may be unnecessary.
| **Looper**
| Used to automate looper functions within Helix Stadium itself. For example, you could place a Looper \> Record flag at the beginning of the first chorus, a Looper \> Stop flag at the end of the chorus, and a Looper \> Play flag at the beginning of the second chorus. Playing the song will automate these functions so you could harmonize with what you played in the first chorus durning the second chorus, without pressing a single footswitch.
| **Utility**
| A catch-all for additional functions that allow Helix Stadium to control itself, including turning the click on and off, entering and exiting the tuner or XY Controller screens, and starting and stopping the stopwatch.
| **Ext Amp**
| Used to automatically switch external amps' channels and/or reverb. Same as Ext Amp commands except they happen automatically.
| **MIDI**
| Transmits a MIDI message from both MIDI DIN and USB. Currently supports Bank/Program, CC, and MMC messages. Can be used to recall presets and control parameters in your external stompboxes, synths, keyboards, or with a MIDI-to-DMX converter, even lighting.
| **Hotkey**
| Transmits a QWERTY HID command (with or without modifiers, such as Shift, Alt, and Command) via USB. Basically the same thing as a Hotkey message on the Command Center page, except it's automatically sent during song playback. Can be used to start/stop a Quicktime video, advance Powerpoint slides, or if you're really ambitious and bored, type an angry email to your boss.
| **Time**
| Each song's Start flag determines the song's initial tempo and time signature, but additional Time flags can be added anytime the song's tempo and/or time signature changes.
## Flag Controls
![SongView-Flags_Annotated.png](SongView-Flags_Annotated.png)
Song View with flags added
![Item 01](01.png) **Cue Panel:** Below the current Song name is the Next Song indicator (below left), which shows the next song to be played. If a song or marker flag has been cued, the Cue panel appears, flashing (below right), indicating what plays when pressing Play. To dismiss the Cue panel, tap Cancel or press FS6 (Cancel). See [**Performing Songs**](https://manuals.line6.com/en/helix-stadium/VERSION/performing-songs.md).
![NextSongIndicator.png](NextSongIndicator.png)
The Next Song indicator
![CuePanel_Marker.png](CuePanel_Marker.png)
The Cue Panel \> a marker is cued
![Item 2](02.png) **Flag List Button:** Tap to open the Flag List, where you can view all the song's current flags in one list, manage, test, rename them, and more. Please see the [**Flag List**](https://manuals.line6.com/en/helix-stadium/VERSION/flag-list.md)section.
![Item 3](03.png) **Start Flag:** All songs include a Start flag, which you can set the song's initial tempo and time signature, as well as recall a specific Stadium preset and snapshot on song start. See [**Start Flag**](https://manuals.line6.com/en/helix-stadium/VERSION/flags.md#start-flag).
![Item 4](04.png) **Flag Pole:** Flags are represented by thin colored vertical lines within the flag field. In the illustration above, a green Marker flag is selected. Turn the Lower Knob to scroll through all available flags. To scroll through all available flags of the same type (say, you want to jump to all MIDI flags), push and turn the Lower Knob.
![Item 5](05.png) **Selected Flag:** Turn the lower knob or tap on a flag within the ruler at the top of the Track Field area to choose a flag. The selected flag appears in the ruler area. (In the image above, Marker \> Verse 2 is selected.) Tap-hold the selected flag's top and drag it left or right, or use the Knobs 1 (Bar), 2 (Beat), and 3 (Tick) to move it to a new location. Tap the selected flag's icon in the ruler to open its [**Action panel**](https://manuals.line6.com/en/helix-stadium/VERSION/flags.md#f87a71e8-eb76-48e8-bd2b-f986446e6642).
![Item 6](06.png) **Playhead:** As playback commences, the playhead (right edge of the blue-highlighted area) moves to the right, indicating the current song location. The playhead's time position is displayed above the Inspector area ( ![Item 9](09.png) ).
![Item 7](07.png) **Track Field:** This main field is where the song's audio track waveforms and all flags are displayed. The ruler across the top displays bars and beats.
* Tap a specific location within the flag field to jump the playhead to that time. Swipe left or right to scroll the flag field. Pinch the flag field horizontally to zoom the timeline in and out.
* Audio track waveforms appear with track names to their left. The height of your added tracks automatically resizes to fill the field's vertical space.
![Item 8](08.png) **Add Flag Button:** Tap the **Add Flag** button ![The Add Flag button](AddFlagButton.png) to add a flag---See [**Adding a Flag**](https://manuals.line6.com/en/helix-stadium/VERSION/flags.md#adding-flag) below.
![Item 9](09.png) **Playhead Location:** Displays the playhead's ( ![Item 6](06.png) ) time position in Bars, Beats, and Ticks.
* Tap anywhere in the Playhead Location area to display the **Transport Panel**.
![10.png](10.png) **Flag Name:** The currently selected flag's icon and name appear here. If the current flag type can be renamed, a "pencil" icon ![FlagNameEditIcon.png](FlagNameEditIcon.png) appears to its right; tap to edit the flag's name.
**Tip:** For Marker type flags, when renamed, the Marker's custom name is also displayed on the Song screen's ruler for reference, as shown in image above for all Markers.
![11.png](11.png) **Flag Parameters:** The current flag's parameters appear in the inspector. Knobs 1 \~ 3 adjust the selected flag's time position.
## Adding a Flag
1. Tap the **Add Flag** button ![The Add Flag button](AddFlagButton.png) ; flag buttons appear along the bottom of the screen (below). Press ![Left arrow page button](Button_PageL.png) **Page Left** / ![Right arrow page button](Button_PageR.png) **Page right** to view more flag buttons.
![Inspector_FlagCategoryButtons.png](Inspector_FlagCategoryButtons.png)
Song \> Add Flag
2. Tap and drag the desired flag button up to the flag field at the location you want it to occur; its parameters appear in the inspector (below). Alternatively, tap the flag button to insert it at the current location.
![Inspector Marker Selected.png](Inspector Marker Selected.png)
Song \> Marker flag
* Adding a Cycle flag actually creates two flags---Cycle Start and Cycle End---with a blue bar connecting them.
* Tap ![Jump to flag button](Jump to flag button.png) to immediately move the Playhead's position to the selected flag.
* Tap on the Playhead location area (above the flag name) to display the Transport Panel---see [**Performing Songs**](https://manuals.line6.com/en/helix-stadium/VERSION/performing-songs.md) for transport functions.
## Selecting Flags
1. From Song View, turn the Lower Knob to scroll through all available flags. Alternatively, tap the top of any flagpole in the ruler area.
2. To scroll through all flags *of the same type*, press and turn the Lower Knob. For example, if a marker flag is currently selected, pressing and turning the Lower Knob scrolls through all Marker flags, skipping over any other flags.
### Flag Action Panel
Tap on a selected flag's icon in the ruler area to open its Action Panel. Depending on the selected flag type, not all Action commands will be available.
**Note:** Start and End flags do not have an Action Panel; these flag types cannot be renamed, duplicated, or cleared.
![Flag Action Panel.png](Flag Action Panel.png)
The Flag Action Panel
| **Flag Action**
| **Description**
| **Test Flag**
| Engages the selected flag so that you can check if your parameter settings are performing the desired function.
| **Rename Flag**
| Lets you name the flag. For example, "Verse 2" is much more meaningful than "Marker 3" and "Strymon Cloud" is more meaningful than "MIDI 7."
| **Duplicate Flag**
| Creates a copy of the selected flag, including all its parameter settings, in the same time location.
| **Clear Flag**
| Clears the selected flag from the song.
| **Clear All Flags**
| Clears all flags from the current song. (Start and End flags cannot be cleared.)
### Moving a Flag
1. Select a flag and turn knobs 1-3 to move its location. Alternatively, tap the flag icon in the time ruler and drag it left or right.
| **Parameter**
| **Description**
| **Bar**
| Sets the flag's bar location.
| **Beat**
| Sets the flag's beat location.
| **Tick**
| Sets the flag's tick location with a resolution of 240 ticks per beat. Press the knob to cycle quarter divisions of a beat---001, 061, 121, and 181 ticks.
## Flag Types
Initially, a new "empty" song already includes a **Start** and **End** type flag. The Start and End flag types are not available from the Add Flag button's list of flag types. To follow are descriptions of the flag types available and their parameters.
### ![StartFlag.png](StartFlag.png) Start Flag
Every song has one Start flag at the very beginning that determines the song's initial time signature and tempo. The Start flag also has the ability to recall a specific preset and snapshot.
**Tip:**Time flags can be added elsewhere in your song for any tempo or time signature changes.
Click to show Start Flag settings...
| **Parameter**
| **Description**
| **BPM \[Whole\]**
| Sets the song's initial tempo with .01 BPM resolution.
| **BPM \[Hundredths\]**
| Sets the song's initial tempo with .01 BPM resolution.
| **Time Signature \[Top\]**
| Sets the song's initial time signature.
| **Time Signature \[Bottom\]**
| Sets the song's initial time signature.
| ***Count In***
| *This parameter is not currently functional. To be added in a future firmware update.*
| **Song Recalls Preset**
| Determines whether selecting a song automatically recalls the preset and/or snapshot as selected with the following parameters. **Note:** A preset or snapshot is only recalled when playing the song if it's not already the current preset or snapshot.
| **Setlist**
| Selects the preset and snapshot to be loaded when the **Song Recalls Preset** switch is **on** . When set to**\[Current\]**, no preset or snapshot is loaded.
| **Preset**
| Selects the preset and snapshot to be loaded when the **Song Recalls Preset** switch is **on** . When set to**\[Current\]**, no preset or snapshot is loaded.
| **Snapshot**
| Selects the preset and snapshot to be loaded when the **Song Recalls Preset** switch is **on** . When set to**\[Current\]**, no preset or snapshot is loaded.
### ![EndFlag.png](EndFlag.png) End Flag
Every song has one End flag at the very end that determines the song's end location, fade out length (if any), and playback behavior for when the song ends. Moving its location trims the end time of the song.
Click to show End Flag settings...
| **Parameter**
| **Description**
| **Fade Out**
| Determines whether a volume fade out is applied to all audio tracks.
| **Fade Length**
| (Grayed out if **Fade Out** is set to **off**.) Sets the fade out duration. The fade out area appears as a triangular shading on the track field.
| **End of Song**
| Determines the behavior when the playhead reaches the End flag. An indicator icon appears on the End flag for the selected action: * ![PuaseAtEnd.png](PuaseAtEnd.png) **Pause (default):** The song pauses at the end and does nothing, maintaining the current preset or snapshot. Pressing Play then loads the next song's assigned preset/snapshot or any other flags at the very beginning of the timeline (if any) and immediately starts song playback. * ![PlayNext.png](PlayNext.png) **Play Next:** The next song (with any assigned preset/snapshot) starts automatically; if the last song is set to "Play Next," the playlist repeats, and Song 1 plays. * ![CueNext_Pause.png](CueNext_Pause.png) **Cue Next:** Similar to Pause at End, except it preloads the next song's preset/snapshot or any other flags at the very beginning of the timeline (if any) and waits for a play command to start playback. If the last song is set to "Cue Next," the playlist repeats, and Song 1 is cued, awaiting a Play command. * ![RepeatSong.png](RepeatSong.png) **Repeat:** The current song automatically restarts from the beginning. * ![CueSame_Pause.png](CueSame_Pause.png) **Cue Same:** Returns to the beginning of the current song and preloads its initial preset/snapshot or any other flags at the beginning of the timeline (if any), but waits for a Play command to start playback. **Note:** The End flag's play and preset/snapshot recall behaviors are superseded by the current **Global Settings \> Songs \> Select Song** and **Song Play** settings. Please review these [**Global Settings**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#globals-songs) descriptions and select the desired behaviors.
| **Gap Before Next Song**
| (Grayed out if **End of Song** is set to **Pause** .) When **on** , places a variable, silent gap (determined by **Gap Length**) between the end of the current song and the beginning of the next song.
| **Gap Length**
| (Grayed out if **Gap** is set to **off**.) Sets the duration of the gap.
### ![Marker Flag Type.png](Marker Flag Type.png) Marker Flag
Markers are used to jump to various locations in a song and for rearranging your song on the fly during performance. The flag top on the Song screen displays a small yellow pause icon when its Pause at Marker is set to "On". As with Start flags, Marker flags can also recall a specific preset and snapshot.
**Tip:** If you rename a Marker flag (tap on the pencil icon ![Marker Rename Button.png](Marker Rename Button.png) at right of the selected Marker's name in the Inspector), the custom name also appears on the Song screen's ruler ![Marker Name - Ruler.png](Marker Name - Ruler.png) . This can help you more easily indicate your song parts (Verse, Chorus, Feedback Solo, etc.).
Click to show Marker Flag settings...
| **Parameter**
| **Description**
| **Count In**
| This feature is not currently functional. It will be implemented in an upcoming firmware update.
| **Pause at Marker**
| When set to **On** , playback pauses at the marker's location. When **On** , a pause icon indicator appears on the marker ![Pause Icon Marker.png](Pause Icon Marker.png) .
| **Cycle Marker**
| Determines whether the playback cycles between the selected marker and the next marker. (Note that there must be an additional marker flag at a later time position within the song for a cycle region to be created.) Tap the transport Cycle button ![Cycle label indicating In and Out points are set](Cycle_InAndOutSet.png) or Transport Mode FS4 while playback is within the cycle region to engage/disengage cycled playback. **Tip:** You can alternatively add a dedicated **Cycle flag** to create a cycled region---see the following flag type.
| **Skip Marker**
| When set to **On** , playback skips to either the song's next Marker flag (assuming its Skip Marker parameter is set as **Off**) or to the End flag if no later Marker flag exists. You'll see the audio content to the right of the Marker slightly dimmed, indicating it will be skipped during playback.
| **Marker Recalls Preset**
| Determines whether reaching a marker automatically recalls a preset and/or snapshot. Set to **On**, then use the next 3 parameters to choose the preset/snapshot to be loaded.
| **Setlist**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. Turning **Recall Preset at Marker** automatically fills Knobs 6-8 with **\[Current\]** for the selected setlist, preset, and snapshot. If every marker's Recall Preset at Marker is enabled and set to the same preset, the preset is never reloaded. If only **Snapshot** is changed, only the snapshot of the current preset is recalled.
| **Preset**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. Turning **Recall Preset at Marker** automatically fills Knobs 6-8 with **\[Current\]** for the selected setlist, preset, and snapshot. If every marker's Recall Preset at Marker is enabled and set to the same preset, the preset is never reloaded. If only **Snapshot** is changed, only the snapshot of the current preset is recalled.
| **Snapshot**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. Turning **Recall Preset at Marker** automatically fills Knobs 6-8 with **\[Current\]** for the selected setlist, preset, and snapshot. If every marker's Recall Preset at Marker is enabled and set to the same preset, the preset is never reloaded. If only **Snapshot** is changed, only the snapshot of the current preset is recalled.
### ![Cycle Flag Type.png](Cycle Flag Type.png) Cycle Flag
Cycle flags repeat a section of the song for repeated jamming. Cycle Start and End points can also be entered in real time by pressing Transport mode's Cycle footswitch (FS4). By default, the Cycle End flag is added 8 bars later than the Cycle Start flag. You can tap on the Cycle In or Out flag in the ruler area to select it and use Knobs 1, 2, and 3, or drag the flag, to adjust its time position.
**Note** : To **Clear** a Cycle flag completely from the song, tap and hold the on-screen Transport Panel's **Cycle** button for 2 seconds, until it flashes. Or, click at the top of either the Cycle In or Out flag in the ruler area and select **Clear Flag** from the action menu.
Click to show Cycle Flag settings...
| **Parameter**
| **Description**
| **Cycle Count**
| When set to **Infinite**, the Cycle loops forever, until disabled by pressing the Cycle button or Transport \> Cycle footswitch. When set to a number, the Cycle loops for that number of times, after which playback continues as normal.
| **Retrigger Flags**
| When set to **On** , any flags between the Cycle In and Cycle Out flags are retriggered during every cycle. When **Off**, any flags between the Cycle Start \& End markers are triggered only during the first play cycle and ignored every subsequent cycle.
### ![Snap-Preset Flag Type.png](Snap-Preset Flag Type.png) Preset/Snap Flag
Preset/Snap flags are used to automatically switch presets and/or snapshots during a song. Note that Start flags and Markers can also recall presets and/or snapshots, so these may be unnecessary.
Click to show Preset/Snap Flag settings...
| **Parameter**
| **Description**
| **Setlist**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. The default **\[Current\]** option performs no action (the current preset or snapshot is not reloaded). If only **Snapshot** is changed from the default, the snapshot of the current preset is recalled.
| **Preset**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. The default **\[Current\]** option performs no action (the current preset or snapshot is not reloaded). If only **Snapshot** is changed from the default, the snapshot of the current preset is recalled.
| **Snapshot**
| Sets the desired Stadium Setlist, Preset, and Snapshot to be recalled. The default **\[Current\]** option performs no action (the current preset or snapshot is not reloaded). If only **Snapshot** is changed from the default, the snapshot of the current preset is recalled.
### ![Looper Flag Type.png](Looper Flag Type.png) Looper Flag
Looper flags are used to automate looper functions within Helix Stadium itself. For example, you could place a Looper \> Record flag at the beginning of the first chorus, a Looper \> Stop flag at the end of the chorus, and a Looper \> Play flag at the beginning of the second chorus. Playing the song will automate these functions, so you could harmonize with what you played in the first chorus during the second chorus, without pressing a single footswitch.
Click to show Looper Flag settings...
| **Parameter**
| **Description**
| **Function**
| Selects the function to be triggered for the Looper block within the current preset. Adding a Deluxe Looper type block within the current preset is recommended.
### ![Utility Flag Type.png](Utility Flag Type.png) Utility Flag
Utility flags represent a catch-all for additional functions that allow Helix Stadium to control itself, including turning the click on and off, engaging and exiting the tuner or XY Controller screens, or starting and stopping the stopwatch.
**Tip:** Typically, you'll want to add Utility flags in pairs. For example, if you add a Utility flag for **Tuner On** , add another Utility flag for **Tuner Off** at the desired later time location in your song, so that it exits from the Tuner back to the Song screen.
Click to show Utility Flag settings...
| **Parameter**
| **Description**
| **Function**
| Sets the utility function to be triggered.
### ![ExtAmp Flag Type.png](ExtAmp Flag Type.png) Ext Amp Flag
Ext Amp flags are used to automatically switch external amps' channels and/or reverb. Same as Ext Amp commands, except they happen automatically.
**Note:** Global Settings \> Switches/Pedals \> Control A (Tip), Control B (Ring), Control C (Tip) ![Helix Stadium XL only](a707f221-b060-48c7-9e7b-dac0e2dac117) , and/or Control D (Ring) ![Helix Stadium XL only](a707f221-b060-48c7-9e7b-dac0e2dac117) must be set to Ext Amp for Ext Amp flags to work.
**Important!** Send Ext Amp commands utilize "short-to-sleeve" footswitch inputs to control channel, reverb, and/or tremolo, and have been tested with many common amplifiers. Unfortunately, this does not guarantee compatibility with all products. Depending on the channel switching jack's circuitry, the Ext Amp function may not operate as expected. Connecting to any other input could cause permanent damage to both your amp and Helix Stadium device. If you're unsure whether your amp has short-to-sleeve inputs, please contact the manufacturer.
Click to show Ext Amp Flag settings...
| **Parameter**
| **Description**
| **Select**
| Selects the Stadium **Control** jack to which the Ext Amp switch command is routed.
| **State**
| Selects the Open or Closed switch state message to send.
### ![MIDI Flag Type.png](MIDI Flag Type.png) MIDI Flag
Transmits a MIDI message from both MIDI DIN and USB. Currently supports Bank/Program, CC, and MMC messages. Can be used to recall presets and control parameters in your external stompboxes, synths, keyboards, or with a MIDI-to-DMX converter, even lighting.
**Note:** [**Global Settings \> MIDI \>**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md) **MIDI Over USB C** must be set to "On" (the default), and the **Send MIDI PC** set to the desired port (MIDI Out, USB, or both) for Stadium to send MIDI PC messages.
Click to show the MIDI Flag Settings...
| **Type**
| **Parameter**
| **Description**
| **Bank/Prog**
| **MIDI Channel**
| Sets the MIDI Channel on which the Bank/Prog message is sent.
| **Bank/Prog**
| **Bank MSB (CC00)**
| Sets the Bank "Most Significant Bit" value. If the device you want to control doesn't respond to MSB, leave this off.
| **Bank/Prog**
| **Bank LSB (CC32)**
| Sets the Bank "Least Significant Bit" value. If the device you want to control doesn't respond to LSB, leave this off.
| **Bank/Prog**
| **Program Change**
| Sets the Program Change number.
| **CC**
| **MIDI Channel**
| Sets the MIDI Channel on which the CC message is sent.
| **CC**
| **CC#**
| Sets the Control Change (also commonly called "Continuous Controller") number.
| **CC**
| **Value**
| Sets the Control Change value.
| **Note**
| **MIDI Channel**
| Sets the MIDI Channel on which the Note message is sent. **A Note On message is sent, using your configured Note (C -1 to G 9), followed by a Note Off. The duration of time between the Note On and Note Off messages is determined by your Length values.**
| **Note**
| Sets the Note value (from C -1 to G 9).
| **Velocity**
| Sets the velocity of the Note.
| **Length (Bars)**
| Determine the time interval between the Note On message and the subsequent Note Off message (default is 10 Ticks).
| **Length (Beats)**
| Determine the time interval between the Note On message and the subsequent Note Off message (default is 10 Ticks).
| **Length (Ticks)**
| Determine the time interval between the Note On message and the subsequent Note Off message (default is 10 Ticks).
| **MMC**
| **Message**
| Sets MIDI Machine Control message type.
### ![Hotkey Flag Type.png](Hotkey Flag Type.png) Hotkey Flag
Hotkey flags transmit a QWERTY HID command (with or without modifiers, such as Shift, Alt, and Command) via USB. Basically the same thing as a Hotkey message on the Command Center page, except it's automatically sent during song playback. Can be used to start/stop a Quicktime video, advance Powerpoint slides, or if you have more time than common sense, type a scathing critique of Line 6 in the YouTube comment section.
Click to show the Hotkey Flag Settings...
| **Parameter**
| **Description**
| **Modifier 1**
| Determines the modifiers (if any) sent with the hotkey HID message. If your hotkey doesn't have modifiers, set all three to "None." **Mac** = Command, **PC** = Alt; Modifiers are transmitted in order (1-3), followed by the Keystroke
| **Modifier 2**
| Determines the modifiers (if any) sent with the hotkey HID message. If your hotkey doesn't have modifiers, set all three to "None." **Mac** = Command, **PC** = Alt; Modifiers are transmitted in order (1-3), followed by the Keystroke
| **Modifier 3**
| Determines the modifiers (if any) sent with the hotkey HID message. If your hotkey doesn't have modifiers, set all three to "None." **Mac** = Command, **PC** = Alt; Modifiers are transmitted in order (1-3), followed by the Keystroke
| **Keystroke**
| Sets the alpha, numeric, or other computer keyboard key value to be sent.
### ![Time Flag Type.png](Time Flag Type.png) Time Flag
Each song's [**Start flag**](https://manuals.line6.com/en/helix-stadium/VERSION/flags.md#start-flag) determines the song's initial tempo and time signature, but additional Time flags can be added anytime the song's tempo and/or time signature changes.
Click to show the Time Flag Settings...
| **Parameter**
| **Description**
| **BPM \[Whole\]**
| Sets the tempo change at the Time flag's location with .01 BPM resolution.
| **BPM \[Hundredths\]**
| Sets the tempo change at the Time flag's location with .01 BPM resolution.
| **Time Signature \[Top\]**
| Sets the time signature at the Time flag's location.
| **Time Signature \[Bottom\]**
| Sets the time signature at the Time flag's location.
