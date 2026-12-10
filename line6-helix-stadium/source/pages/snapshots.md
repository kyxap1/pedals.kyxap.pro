 Breadcrumbs
# [] Snapshots
Please check out the video below for an overview of configuring and using Snapshots on Helix Stadium. Then consult the sections on this page for additional details. [
https://youtu.be/zHsaYtG_fvo ](https://youtu.be/zHsaYtG_fvo)
## [What-are-Snapshots?] What are Snapshots?
 <IMG 21cea61c_Button_SnapsCamera.png 76x51 alt='Snapshot camera icon button'> Snapshots are basically presets within a preset.
**Okay, but what does that mean?**
Imagine you have an army of pet octopuses, all slithering around your amp and pedalboard. Instead of tap dancing on your pedals (and accidentally stepping on a tentacle), you shout, “Okay, gang—here’s the verse... now!” and your octopuses switch some pedals on, switch other pedals off, and tweak all your amps and pedals’ knobs to make the best possible settings for your song’s verse, all seamlessly with spillover delay and reverb trails. Then you shout, “Ready for the chorus... now!” and your octopuses instantly tweak everything for your song’s chorus. That’s the power of snapshots. <IMG e9289ea4_Stadium_SnapshotOctopuses.png 788x574 alt='Stadium_SnapshotOctopuses.png'> “Okay gang—here’s the verse… now!”
The only thing your octopuses/snapshots can’t do is rearrange your pedalboard or swap out an effect or amp for a different one (unless both effect or amp blocks exist in the same preset). The octopuses can remember eight separate groups of on/off statuses and setting tweaks per preset (say, for your intro, verse, chorus, solo, overindulgent noise segue, etc.); that is, Helix Stadium has eight snapshots per preset.
Depending on how you set them up, snapshots can act as eight variations of the same tone, eight drastically different tones, or any combination thereof—all within the same preset.
### [What-Can-Snapshots-Store?] What Can Snapshots Store?
-
**Block Bypass:** The bypass (on/off) state of any processing blocks (except a Looper), independent of any footswitch bypass assignments. This also includes bypassing Split blocks and configuring complete switchable path routing changes.
[[panel-content]]
**Note:** The bypass state of blocks is automatically stored and recalled per snapshot. To exclude a block’s bypass state from being affected by snapshots, see the [**Using Snapshots**](/en/helix-stadium/live/snapshots#using-snapshots) steps below.
-
**Parameter Control:** The values of any Snapshot Control-enabled parameters on the Home > Edit screen.
-
**Command Center Values**: The values of any Snapshot Control-enabled command parameters on the [**Command Center**](/en/helix-stadium/live/command-center) screen.
-
**Tempo**: The current system tempo, if [**Global Settings > Tempo/Click**](/en/helix-stadium/live/global-settings) > **Tempo Select** is set to “Snapshot.” (By default, it’s set to “Per Preset.”)
[[panel-content]]
**Important!** Snapshots make it easy for multiple blocks assigned to the same stomp switch to potentially end up in unexpected states. For example, if FS2 toggles between Delay (ON) and Reverb (OFF) blocks and a snapshot turns a Reverb block on, FS2’s behavior will suddenly change to turning both blocks on and off together.
## [The-Snapshot-Panel] The Snapshot Panel
**In the header, tap the Snapshot ** <IMG 21cea61c_Button_SnapsCamera.png 76x51 alt='Snapshot camera icon button'> ** icon.** The Snapshot panel appears: <IMG 121b91e6_SnapshotPanel_Annotations.png 640x423 alt='SnapshotPanel_Annotations.png'> The Snapshot Panel
 <IMG f4656e7d_01.png 34x33 alt='Item 01'> **Snapshot Icon:** Tap <IMG 21cea61c_Button_SnapsCamera.png 76x51 alt='Snapshot camera icon button'> to open the Snapshot panel. The icon’s number indicates the currently loaded snapshot, and its camera outline color denotes whether **Discard Edits** is off (white) or on (red).
 <IMG e2ff707f_02.png 34x33 alt='Item 2'> **Snapshots 1~8:** Tap a snapshot in the panel to select it. Snapshots can also be selected from [**Snapshot Footswitch Mode**](/en/helix-stadium/live/top-panel-and-footswitches#15438cb2-d83e-49c8-aba2-4656fcfeb9da).
 <IMG 906fdf17_03.png 34x33 alt='Item 3'> **Sidebar:** Tap an item in the sidebar:
-
**Rename/Color**: Customizes the selected snapshot’s name (Intro, Verse, Shred Solo, FX Off, etc.) and color. See [**Renaming and Coloring Snapshots**](/en/helix-stadium/live/snapshots#renaming-snapshots).
-
**Copy** and **Paste Snapshot**: Instead of recreating all the settings of additional snapshots from scratch, copy one snapshot’s contents to a different snapshot and edit just the settings you want to change.
-
**Discard Edits**: Say you’re on Snapshot 2 (Verse), and you change a few things—switch a delay block on, switch a mod block off, tweak a distortion’s Drive parameter, etc. If you switch to Snapshot 3 (Chorus) and then back to Snapshot 2 for the second verse, should Helix Stadium recall those changes or return Snapshot 2 to its state when the preset was last saved? There’s no right answer; therefore, Stadium lets you choose:
-
**Discard Edits OFF (default):** The camera outline is white <IMG 21cea61c_Button_SnapsCamera.png 76x51 alt='Snapshot camera icon button'> and any snapshot edits are remembered when jumping from snapshot to snapshot and appear as you last left them.
-
**Discard Edits ON:** The camera outline is red <IMG c51da76c_SnapshotCameraDiscard.png 87x60 alt='Snapshot camera button appears red when Discard Edits in enabled'> and any snapshot edits are discarded when jumping from snapshot to snapshot and appear as the preset was last saved. If you want to save changes made to a snapshot while **Discard Edits** is on, **press SAVE twice before selecting another.**
-
**MIDI Recall:** Displays the MIDI messages required to recall the current Setlist, Preset, and Snapshot. See [**MIDI**](/en/helix-stadium/live/midi).
## [Using-Snapshots] Using Snapshots
1.
From Preset or Combo Footswitch Mode, **Press FS1 (Bank Up) and FS7 (Bank Down) together**. Alternatively, **press-hold FS6 (MODE) and then the SNAPSHOT switch.** Snapshot mode appears (see below).
1.
**Press one of the 8 snapshot switches to select a different snapshot.** Alternatively, **tap the Snapshot ** <IMG 21cea61c_Button_SnapsCamera.png 76x51 alt='Snapshot camera icon button'> ** icon in the header and then tap the desired snapshot.** <IMG d610c16e_Stadium_SnapshotMode.png 656x189 alt='Stadium_SnapshotMode.png'> Helix Stadium XL’s Snapshot mode <IMG 6dd3c380_Stadium%20Snapshot%20FS%20Mode.png 640x400 alt='Stadium Snapshot FS Mode.png'> Helix Stadium’s Snapshot mode (Home > Play view)
-
If you select a snapshot that hasn’t yet been configured, it appears the same as the snapshot you came from. As soon as you edit a new snapshot (say, by enabling or bypassing an amp or effect block), the snapshot becomes “active” and remembers any block bypass state and snapshot-assigned parameter values.
[[panel-content]]
**Note:** If you want Snapshot footswitches to automatically jump back to the previous footswitch mode after selecting one, set [**Global Settings > Switches/Pedals**](/en/helix-stadium/live/global-settings)** > Snapshot Mode Return** to “Automatic.”
1.
**Adjust the preset by doing one or more of the following:**
-
**Turn one or more effects on or off by pressing stomp mode footswitches or tapping their bypass icon ** <IMG 5dcd9ac8_BypassButton.png 30x33 alt='The Bypass button'> . Snapshots remember every block’s on/off state
-
You can disable this behavior per block: **Tap the selected block to open the Action Panel, then tap the Snapshots Set Bypass toggle OFF.** When off, the block’s bypass state won’t change when switching snapshots.
-
To adjust a Home > Edit screen’s block parameter AND have it automatically update per snapshot, **press and turn**** the knob.** Alternatively, **tap the parameter to open the Parameter panel and then turn the Snapshot Ctrl toggle ON in the sidebar.** The parameter’s value appears white (see below left).
-
To adjust a [**Command Center**](/en/helix-stadium/live/command-center) parameter AND have it automatically update per snapshot, **press and turn the command’s parameter knob.** Alternatively, **tap the parameter to open the Parameter panel and then turn the Snapshot Ctrl toggle ON in the sidebar ** <IMG 41d6f585_SnapCtrlSwitch.png 213x51 alt='Snapshot Control enable-disable switch'> **.** The parameter’s value appears white (see below right). <IMG 17db70ac_Stadium_SnapshotParam.png 213x158 alt='Stadium_SnapshotParam.png'> Snapshot-enabled block parameter (white value text) <IMG be1a8d70_Stadium_SnapshotCommand.png 213x158 alt='Stadium_SnapshotCommand.png'> Snapshot-enabled command parameter (white value text)
1.
**Switch back to the snapshot you started with.** Helix Stadium instantly and seamlessly returns to its previous state.
[[panel-content]]
**Note:** To disable snapshot control of a parameter, **tap the parameter to open the Parameter panel and tap the Snapshot Ctrl toggle OFF**.
[[panel-content]]
**Tip: **Save the preset with the desired snapshot loaded so that it is automatically selected when the preset is loaded.
### [Renaming-and-Coloring-Snapshots] Renaming and Coloring Snapshots
1.
From the Snapshot panel, **tap Rename/Color ** <IMG a5078b2b_RenameSnapshotOption.png 187x41 alt='The Rename - Color option'> ** in the sidebar.** <IMG ad5f0d18_RenamingSnapshot.png 640x400 alt='Renaming a Snapshot'> Snapshot panel > Rename/Color
1.
Type in your custom snapshot name.
1.
Optional: **Tap one of the colors at the bottom of the screen to change the snapshot’s color**; for example, <IMG cffbae33_ColoredSnapshot.png 255x46 alt='The camera icon for a colored snapshot'> .
1.
**When finished, tap ** <IMG 4d81163e_DoneButton.png 185x72 alt='The Done button'> **.**
### [Copying/Pasting-a-Snapshot] Copying/Pasting a Snapshot
Instead of creating a new snapshot from scratch, you may want to copy an existing one to another snapshot location and tweak just a few things.
1.
**Select the snapshot you want to copy.**
1.
From the Snapshot panel, **tap Copy Snapshot ** <IMG e2427022_CopySnapshot.png 212x46 alt='CopySnapshot.png'> **.**
1.
**Select the snapshot you want to overwrite and tap ** <IMG f0ecf62e_PasteSnapshot.png 215x50 alt='PasteSnapshot.png'> **.**
### [Swapping-Snapshots] Swapping Snapshots
1.
**From Snapshot footswitch mode, touch-hold the two stomp switches you’d like to swap.** A dialog appears, asking if you’d like to swap them.
1.
**Tap Yes, Swap.**
[[panel-content]]
### [Tips-for-Creative-Snapshot-Use] **Tips for Creative Snapshot Use**
-
Turn any Delay, Reverb, and/or FX Loops blocks’ **Trails** parameter to “On” for seamless spillover when switching between snapshots.
-
Worried that further tweaking might make your tone worse, not better? Snapshots are a great way to compare minor changes between tones without taking your hands off the guitar.
-
Set different keys in Harmony Delay blocks or intervals in Pitch blocks per snapshot.
-
Having difficulty maintaining consistent volume? Set the Output block’s Level parameter per snapshot.
-
In a preset that includes a Looper block, open Command Center and configure an Instant command with the Looper > Play message assigned for Snapshot 7 and with the Looper > Stop message assigned for Snapshot 8. Now record a loop, and you can toggle between Snapshot 7 and 8 to play and stop your loop (along with any other actions you set to happen on these two snapshots).
-
Automate snapshot loading using Stadium’s powerful Showcase functionality. You can configure Preset/Snapshot and Marker type flags within your Showcase songs to automatically load the desired presets and snapshots during playback. See the [**Song View >Flags**](/en/helix-stadium/live/flags) page.
