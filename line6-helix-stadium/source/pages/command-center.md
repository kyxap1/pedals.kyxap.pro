 Breadcrumbs
# [] Command Center
Helix Stadium also just so happens to be a world-class master remote control for your entire touring or studio rig. Any of its Stomp A and B footswitches (onboard or externally-connected), expression pedals (onboard or externally-connected), external triggers or contact microphones, or even its XY controller can be used to send a variety of messages to external gear—or even Helix Stadium itself! The source determines the type of available messages and includes:
-
MIDI CCs to change the presets in external effects pedals, guitar amps, synths, drum machines, or even other multieffects
-
MIDI Notes to trigger the sounds in synths, keyboards, samplers, or drum modules
-
External Amp switching to change the channel or turn reverb on and off on a guitar or bass amplifier
-
QWERTY keystrokes over USB to control practically any software in your computer (example: sending a spacebar message to start and stop your DAW, Spotify, YouTube, etc.)
-
Custom preset or snapshot footswitch layouts on Stomp A and B modes, even alongside your blocks
-
Custom looper layouts on Stomp A and B modes, even alongside your blocks
-
Custom song transport layouts on Stomp A and B modes, even alongside your blocks
-
A handful of utility functions (such as Quicksave, Mute All, and Stopwatch Start/Stop/Reset) on Stomp A and B modes, even alongside your blocks
In addition, each preset has up to 16 **Instant** <IMG 141c72d5_InstantSource.png 55x70 alt='Command Center Instant source controller'> type command sources, used to transmit messages automatically when a Helix Stadium preset is recalled. You can even choose which command values are transmitted when a Snapshot is recalled. Note that you’ll see some different command parameters available for Instant command sources as compared to switch and expression pedal source, as listed in the [**Commands**](https://ygg-manuals.atlassian.net/wiki/spaces/line6/pages/9339052/Command+Center#command_center_command_types) section on this page.
[[panel-content]]
**Note:** Due to the slight differences in available Expression and Control features between Helix Stadium XL <IMG e86061ed_Icon_XL.png 244x123 alt='Helix Stadium XL devices only'> and Helix Stadium, the Command Center options differ accordingly.
## [Assigning-a-Command] Assigning a Command
1.
**Tap the main Menu icon ** <IMG 5715548f_MenuButtton.png 54x51 alt='The Menu button.'> ** and then Command Center ** <IMG 36adc67f_Button_MenuCommandCenter.png 162x135 alt='The Command Center menu button.'> **.** The Command Center appears: <IMG 4044bc3f_StadiumXL_MainCmdCtrScreen.png 640x400 alt='StadiumXL_MainCmdCtrScreen.png'> Helix Stadium XL’s Command Center <IMG dc8ed037_Stadium_CmdCtr_Main.png 640x400 alt='Stadium_CmdCtr_Main.png'> Helix Stadium’s Command Center
1.
**Tap the footswitch, pedal, or X or Y Controller axis ** <IMG 3fbce663_XY_AxisControllers.png 94x49 alt='X-Axis and Y-Axis Controllers'> **you wish to use to send the command. **To view Instant commands, **tap the ** <IMG 141c72d5_InstantSource.png 55x70 alt='Command Center Instant source controller'> ** icon**; the 16 instant commands appear (below left)**. **To view External Controllers on Helix Stadium XL <IMG e86061ed_Icon_XL.png 244x123 alt='Helix Stadium XL devices only'> , **tap the ** <IMG c091cb16_ExpPedalButton.png 71x71 alt='The External - Expression Pedal Button'> ** icon**; External Controllers A, B, C, and D appear (below right). <IMG 72dd1e46_InstantCommandPanel.png 640x400 alt='The Instant Command view'> Command Center > Instant commands <IMG 47a1c604_XL_ExternalControllers.png 640x400 alt='XL_ExternalControllers.png'> Helix Stadium XL’s Command Center > External controllers
[[panel-content]]
*******Note:** External triggers, switches, and expression pedals are only available if selected from [**Global Settings > Switches/Pedals >**](/en/helix-stadium/live/global-settings#1b3d3cab-4eeb-4180-9df0-5bbc9f71a3fe)** Control A (Tip)**, **Control B (Ring)**, **Control C (Tip)**, and/or **Control D (Ring)**. By default, **Control A (Tip)** is set to EXP Pedal A, and **Control B (Ring)** is set to EXP Pedal B.
1.
**Tap a colored box in the inspector to choose the command type for the selected source** (see below). The command’s parameters appear in the inspector.
-
Not all command sources can send the same types of commands
-
A turquoise triangle <IMG 30f54d16_CC_Assignment.png 24x13 alt='CC_Assignment.png'> appears above any source with one or more commands assigned to it. <IMG aeb6f2f8_CommandCtr_InspectorCategories.png 640x91 alt='The Command Center inspector - command categories'> Command Center > command types
1.
**Turn Knobs 1~8 to adjust the command’s settings.**
-
Stomp A and B switches, the EXP toe switch, external switches, and triggers display two tabs in the inspector (below). To create a second command, **tap the right tab and repeat steps 3 and 4 above.**
-
Each of the two commands allows an **Action** (**Action 1** and **Action 2**, respectively) to be assigned for the switch: **Press**, **Release**, **Hold**, or **Toggle** (or for triggers, **Strike** or **Toggle**).
-
If the first command's action is set to **Toggle**, the second is locked to **Toggle** and grayed out. This lets you configure something like a MIDI CC on/off assignment to a switch, where the same CC number is used for each message with two different CC values, such as 0 and 127. <IMG 2bbc3e1f_CmdCenter_InspectorTabs.png 625x94 alt='CmdCenter_InspectorTabs.png'> Command Center > two command tabs
### [Using-the-Parameter-Panel] Using the Parameter Panel
Once you’ve selected a command category, optionally tap directly on a controller parameter within the Inspector to open it within the Parameter panel for easy editing.
-
**Snapshot Ctrl:** Enable the switch to have the parameter’s value stored with the preset’s snapshots and sent when recalling snapshots—see the next section.
### [Snapshot-Control-of-Commands] Snapshot Control of Commands
Just as block parameters on the home screen, command parameters can also be enabled for snapshot control. When enabling snapshot control for a command parameter, the value can change per snapshot. (Action and MIDI > Command parameters cannot be assigned).
By default, snapshot control of command parameters is disabled. To enable it:
1.
**To enable snapshot control of a command parameter, press ****and turn**** the parameter’s knob.** Its value turns white (below left). Alternatively, **tap the parameter to open the parameter panel, and in the sidebar, tap the Snapshot Ctrl toggle** <IMG 48c869e5_SnapshotCtrl_On.png 111x19 alt='SnapshotCtrl_On.png'> **on **(below right). <IMG d99e3dd5_Stadium_SnapshotCommand.png 213x158 alt='Stadium_SnapshotCommand.png'> Snapshot-enabled command parameter (white value text) <IMG 83d10e5a_CmdCtr_ParameterPanel.png 640x400 alt='CmdCtr_ParameterPanel.png'> Command Center > Parameter Panel
[[panel-content]]
**Note:** An Instant <IMG 141c72d5_InstantSource.png 55x70 alt='Command Center Instant source controller'> command is automatically sent on preset recall. An Instant command’s values can also change upon snapshot recall by enabling the Snapshot Control, as described above.
### [Source-Controller-Types] Source Controller Types
The type of available messages is determined by the source. Also see the [**Commands**](/en/helix-stadium/live/command-center#command_center_command_types) section below.
| |
**Controller** |
**Supported Commands** |
**Notes**
| | <IMG 8d4e2c66_StompFootswitch.png 80x83 alt='Command Center Stomp footswitch'>
**Stomp A and Stomp B switches** |
Support assignment of all command types.
Up to two commands can be assigned per Stomp switch.
**Note:** Command Center assignments cannot be made to FS6 (Mode) or F12 (TAP). |
These are the physical footswitches on your Stadium device. Assignments can be made on both the Stomp A and Stomp B mode switches.
| | <IMG 52bef10b_EXPPedal.png 104x217 alt='The Command Center Expression Pedal source.'>
**Expression Pedals** |
Support assignment of **MIDI CC** commands only.
One command can be assigned per pedal. |
**Helix Stadium XL** <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> includes an onboard expression pedal and up to four external expression pedals.
**Helix Stadium** supports up to two external expression pedal controllers.
Note that you’ll need to set the respective [**Global Settings > Switches/Pedals** **>**](/en/helix-stadium/live/global-settings#1b3d3cab-4eeb-4180-9df0-5bbc9f71a3fe)** Control A~D** jack to “EXP In” for each connected pedal.
| | <IMG 2f3f93c5_ToeSwitch.png 67x74 alt='ToeSwitch.png'>
**Toe Switch -** <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> |
Supports assignment of all command types.
Up to two commands can be assigned. |
This is the switch that is toggled via the Helix Stadium XL <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> onboard Expression Pedal.
| | <IMG 3b3b6e79_X-YAxisSources.png 181x88 alt='X-YAxisSources.png'>
**X-Axis and Y-Axis ** |
Support assignment of **MIDI CC **commands only.
One command can be assigned for each of the X-Axis and Y-Axis controllers. |
These allow you to use the Stadium <IMG 7316c363_Button_XY.png 47x40 alt='Button_XY.png'> [**XY Controller**](/en/helix-stadium/live/bypass-and-controller-assign#377e08e1-7fcb-493f-86d4-0b9867d8d8cf) screen as a touch-pad expression controller, where sliding your finger left and right (X axis) or up and down (Y axis) sends CC messages.
| | <IMG 141c72d5_InstantSource.png 55x70 alt='Command Center Instant source controller'>
**Instant 1~16** |
Support assignment of all command types except **Preset/Snap** and **Utility**. |
Instant Commands are transmitted automatically when a preset is recalled and, optionally, when a snapshot is recalled (assuming the parameter’s Snapshot Control is enabled in the Parameter Panel).
| | <IMG 95507f6a_ABCD_Source.png 58x73 alt='ABCD_Source.png'>
**External Stomp Switches A/B**
**External C/D Switches - ** <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> |
Support assignment of all command types.
Up to two commands can be assigned per switch. |
Much like Stomp A and B Footswitches, external switches can be assigned to any Command Center commands.
| | <IMG 530d36e2_Trigger.png 76x70 alt='Trigger controller'>
**Triggers A/B**
**Triggers C/D -** <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> |
Support assignment of all command types.
Up to two commands can be assigned per switch. |
Typically used to send MIDI commands to trigger drum hits or sample playback, but can be assigned to two of any command types.
## [Commands] Commands
### [[mediaInline]-Preset/Snap-Commands] <IMG 31918248_CC_Preset-SnapButton.png 130x93 alt='Command Center Preset-Snapshot category button'> Preset/Snap Commands
Preset/Snap commands are supported by all sources other than instant commands, expression pedals, and X/Y controllers, and are often used to map presets or snapshots to Stomp A and B switches. <IMG fb8728af_Preset-SnapSettings.png 640x95 alt='Preset-Snapshot Settings'> Command Center > Preset/Snapshot command
-
When **Preset** or **Snapshot** type Commands are selected, additional options are available to choose the target Preset/Snapshot.
-
When the **Preset** command type is selected, you can choose the **Setlist** (via Knob 3) and the **Preset** within that Setlist (via Knob 4).
-
When the **Snapshot** command type is selected, you can choose the desired Snapshot via Knob 3.
-
When assigned to a Stomp A or B footswitch, the Stomp Mode footswitch label displays the preset’s or snapshot’s number and name. Click here to show Preset/Snapshot command settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger (Trigger sources only), or as a Toggle between two values.
| |
**Command** |
Chooses the type of command to be assigned to the selected switch. Different settings become available depending on the command you select here.
| |
**Setlist (Command set to “Preset”)** |
Selects the setlist folder where the preset you wish to load is located.
| |
**Preset (Command set to “Preset”)** |
Selects which preset from the selected setlist is loaded.
| |
**Snapshot (Command set to “Snapshot”)** |
Selects which snapshot is loaded.
### [[mediaInline]-Song-Commands] <IMG a718b5db_CC_SongButton.png 130x94 alt='The Command Center Song command category button'> Song Commands
The Song command category is supported by all source controller types other than expression pedals or X-Axis/Y-Axis controllers. This category includes Song View commands to control song transport functions, navigate between existing songs, or select markers within the current song. This can be a convenient way to load and play songs directly from your preset, without having to change to the dedicated Song View screen.
#### [Song-Settings] Song Settings
Selecting the Song command category displays the **Action** and **Command** settings to choose the type of Song command(s) you wish to assign to the selected switch. <IMG 3bbf1dd5_CmdCtr_SongParameters.png 640x91 alt='CmdCtr_SongParameters.png'> Command Center > Song command
When assigned to a Stomp A or B footswitch, the Song Command type is displayed for the Stomp Mode footswitch label. Click to view Song Command settings…
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger (Trigger sources only), or as a Toggle between two values.
| |
**Command** |
Selects the type of Song command to be assigned to the selected switch.
| |
**Wait** |
Appears for Instant commands only. Determines how long Helix Stadium waits after a preset recall (or if snapshot control is enabled, after a snapshot recall) before the command is sent. Normally, you can keep at the default 0 ms setting. If your Song command is not consistently triggering, try increasing this Wait value slightly to see if that resolves the issue.
### [[mediaInline]-Looper-Commands] <IMG 8c5e9ebd_CC_LooperButton.png 129x92 alt='The Command Center Looper command category button'> Looper Commands
Looper commands are supported by all sources other than expression pedals and X/Y controllers and are often used to map Looper functions to Stomp A and B switches. Although from Instant commands, they can also be used to automatically engage a looper function when recalling a preset or snapshot. <IMG b9f59abd_CommandCenter_LooperCmds.png 640x95 alt='CommandCenter_LooperCmds.png'> Command Center > Looper command Click to show/hide Looper Command settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger (Trigger sources only), or as a Toggle between two values.
| |
**Command** |
Selects the type of Looper command.
| |
**Wait** |
Appears for Instant commands only. Determines how long Helix Stadium waits after a preset recall (or if snapshot control is enabled, after a snapshot recall) before the command is sent.
### [[mediaInline]-Utility-Commands] <IMG 1fbfa9bf_CC_UtilityButton.png 130x93 alt='The Command Center Utility command category button'> Utility Commands
Utility commands are supported by all sources other than Instant commands, expression pedals, and X/Y controllers, and are often used to map select More mode functions to Stomp A and B switches. <IMG 850d2bbf_CommandCenter_UtilityCmds.png 640x94 alt='CommandCenter_UtilityCmds.png'> Command Center > Utility command Click to show/hide Utility Command settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger, or as a Toggle between two values.
| |
**Command** |
Selects the type of Utility command to be assigned to the selected switch.
-
**Save:** Engages preset quicksave, instantly overwriting the current preset’s settings.
-
**Mute All:** Mutes all Helix Stadium audio outputs.
-
**Stopwatch:** Repeated presses start and stop the stopwatch. Pressing and holding resets the stopwatch.
### [[mediaInline]-Ext-Amp-Commands] <IMG f00c328d_CC_ExtAmpButton.png 130x93 alt='The Command Center External Amp command category button'> Ext Amp Commands
Ext Amp commands are supported by all sources other than expression pedals and X/Y controllers and are used to change the channel or turn the reverb on and off in your external amp.
[[panel-content]]
**Note:** Configuring an **Ext Amp** assignment also requires that the respective [**Global Settings > Switches/Pedals**](/en/helix-stadium/live/global-settings#1b3d3cab-4eeb-4180-9df0-5bbc9f71a3fe) **> Control A~D** jack setting is set to “Ext Amp” to allow the jack to route the command signal out. <IMG 4d072686_CommandCenter_ExtAmpInspector.jpg 577x96 alt='CommandCenter_ExtAmpInspector.jpg'> Command Center > Ext Amp command
[[panel-content]]
**Important!**** **Send Ext Amp commands only to amplifiers that utilize “short-to-sleeve” footswitch inputs. Connecting to any other sort of input could cause permanent damage to both your amp and Helix Stadium! If you’re unsure whether your amp has short-to-sleeve inputs, please contact the manufacturer.
Helix Stadium’s ability to control external amp channel, reverb, and/or tremolo switching has been tested with many popular amps and heads. Unfortunately, this does not guarantee compatibility with all products. Depending on the channel switching jack’s circuitry in the guitar amp used, the Ext Amp function may not operate as expected. Click to show/hide External Amp Command settings....
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger, or as a Toggle between two values.
| |
**Select** |
Selects the Stadium control output jack and conductor connection on which the Ext Amp toggle command is sent.
Choose “Tip” or “Ring” to send the Ext Amp switch signal out only to this respective conductor of the TRS output jack. Choose the “A and B” (or “C and D” <IMG e86061ed_Icon_XL.png 31x16 alt='Helix Stadium XL only'> ) to send the signal to both the Tip and Ring conductors of the jack.
| |
**State** |
Appears for Instant commands only. Determines whether recalling the preset (or, if snapshot control is enabled, recalling the snapshot) changes the state of the signal sent to the amp—open or close.
| |
**Wait** |
Appears for Instant commands only. Determines how long Helix Stadium waits after a preset recall (or if snapshot control is enabled, after a snapshot recall) before the command is sent.
### [[mediaInline]-MIDI-Commands] <IMG 206ca00f_CC_MIDIButton.png 129x92 alt='The Command Center MIDI command category button'> MIDI Commands
MIDI commands can be assigned to a source depending on the MIDI Command type selected (see Notes in the table below).
[[panel-content]]
**Note:** By default, MIDI type Command Center messages are transmitted via the 5-pin MIDI OUT and USB MIDI OUT simultaneously. You can customize MIDI behaviors using the [**Global Settings > MIDI**](/en/helix-stadium/live/global-settings#globals-midi) options. <IMG 8e3fe603_MIDISettings.png 640x94 alt='MIDI Settings'> Command Center > MIDI command Click to show/hide MIDI Command settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger, or as a Toggle* between two values.
*******Note:** When selecting Toggle in the left tab, the right tab’s Action parameter is automatically also set to Toggle and becomes non-selectable. This allows you to set the second value for your MIDI Toggle command within the right tab.
| |
**Command** |
Selects the type of MIDI message to be sent. Note that not all sources can send the same messages. Parameters differ slightly depending on the Command type you select here, as indicated int he following descriptions.
| |
**MIDI Channel** |
Selects the MIDI Channel on which the message is transmitted.
| |
**Bank MSB (CC00) **(when Command is set to “Bank/Prog”) |
Sets the Bank MSB (CC#00) value. Select “Off” if the receiving device shouldn’t respond to Bank MSB.
| |
**Bank LSB (CC32) **(when Command is set to “Bank/Prog”) |
Sets the Bank LSB (CC#32) value. Select “Off” if the receiving device shouldn’t respond to Bank LSB.
| |
**Program Change **(when Command is set to “Bank/Prog”) |
Sets the Program Change value to be sent with the Bank/Program message—to load a specific preset within the selected Bank. Select “Off” if the receiving device shouldn’t respond to PC.
| |
**CC# **(when Command is set to “CC”) |
Sets the CC number to be sent.
| |
**Value **(when Command is set to “CC”) |
Sets the CC Value to be sent along with the selected CC number.
Note that you can configure two MIDI CC assignments on a single switch, each with the same CC number, but two different values to “toggle” between them, such as for On/Off parameters, or to set a knob parameter to two different values.
| |
**Min Value** (when Command is set to CC: EXP pedals and X/Y) |
Sets the minimum CC value, such as the “heel” value of an expression pedal.
| |
**Max Value **(when Command is set to CC: EXP pedals and X/Y) |
Sets the maximum CC value, such as the “toe” value of an expression pedal.
| |
**Note **(when Command is set to Note On) |
Sets the MIDI note value (C-1 ~ G9). Middle C is C3. The Note On Command sends a Note On followed by a Note Off message.
**Note: **Line 6 follows Yamaha’s MIDI note spec, where middle C is “C3” (unlike some other gear manufacturers that prefer to say middle C is “C4”).
| |
**Velocity **(when Command is set to Note On) |
Sets the MIDI note’s velocity.
| |
**Note Off **(when Command is set to Note On) |
Determines whether the MIDI note sustains until pressing the switch again and then sends the Note Off message (Latching) or sustains only while the switch is held, and sends the Note Off message on switch release (Momentary). / / **Note:** Footswitch behavior (latching or momentary) is determined per footswitch, not per assignment. Therefore, it is not possible to combine multiple assignments or commands with opposing behavior types on a single footswitch controller.
 / This parameter is not available for the Instant Command - MIDI - Note On command. For an Instant command, a Note Off message is immediately sent after the Note On message.
| |
**MMC ** |
Determines the MIDI Machine Control (MMC) message sent. These commands can be used to control transport functions on external devices or apps that support MMC.
| |
**Wait Time** |
Appears for Instant commands only. Determines how long Helix Stadium waits after a preset recall (or if snapshot control is enabled, after a snapshot recall) before the command is sent.
### [[mediaInline]-Hotkey-Commands] <IMG 5965daef_CC_HotKeyButton.png 128x92 alt='The Command Center Hotkey command Inspector button'> Hotkey Commands
Hotkey commands are supported by all sources other than expression pedals and X/Y controllers. QWERTY hotkeys (computer keyboard shortcuts with or without modifiers, such as Shift, Control, Option/Alt, and Command) can be sent to your Mac, PC, or iOS device via USB, letting you control virtually any DAW, YouTube™, Spotify®, looping software, DJ software, lighting software, and more.
Hotkeys can be assigned to any Stomp A or B footswitch—or Instant command, where they’re automatically sent upon preset recall (or if assigned to snapshot control, snapshot recall). Although you can edit commands from Helix Stadium’s UI, it’s much easier to type in the hotkey keystrokes from the Helix Stadium app. <IMG eee9b332_HotKeySettings.png 640x95 alt='HotKey Settings'> Command Center > Hotkey command Click to show/hide Hotkey Command settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Action** |
Selects the action for which the switch’s assigned command is executed: On Press, on Release, when Holding the switch down, on the Strike of a trigger, or as a Toggle between two values.
| |
**Modifier 1** |
Sets up to three key modifiers to be sent with the keystroke.
The “Mac/PC” option corresponds to the “Command” key on macOS systems and the “Windows” key on Windows systems. Choose “None” if no modifier is required.
| |
**Modifier 2**
| |
**Modifier 3**
| |
**Keystroke** |
Sets the alpha, numeric, or other computer keyboard key value to be sent.
| |
**Wait Time** |
Appears for Instant commands only. Determines how long Helix Stadium waits after a preset recall (or if snapshot control is enabled, after a snapshot recall) before the command is sent.
### [Command-Center->-Action-Panel] Command Center > Action Panel
1.
**On the Command Center screen, tap the selected source.** Its Action Panel appears: <IMG a0a0dc2a_Command%20Center%20Action%20Panel.png 262x232 alt='Command Center Action Panel.png'>
-
**Copy Command:** Copies the command (or for dual commands, both) to the clipboard for pasting onto a different source, even in a different preset.
-
**Copy All Commands:** Copies all commands in the preset to the clipboard. This is useful for opening a different preset and then using **Paste All Commands** to apply the full set of copied commands to it.
-
**Paste Command/Paste All Commands:** After you’ve used the **Copy Command** to copy an individual controller’s commands, select the desired target controller (within the same or different preset) and tap **Paste Command**. Note that only commands supported by the target controller can be pasted. After you’ve used the **Copy All Commands** to copy an entire preset’s set of Command Center assignments, load the desired target preset, select any controller within the Command Center window to display the Action panel again, and select **Paste All Commands**. All commands are pasted into the new preset.
[[panel-content]]
Using **Paste Command** or **Paste All Commands** will overwrite existing assignments for the selected target controller(s).
-
**Clear Command:** Select any controller that includes one or two command assignments. If the controller contains two command assignments, tap the command’s Inspector tab for the assignment you wish to clear first. Tap the controller to display the Action panel, and tap **Clear Command** to remove the selected command assignment only. Repeat, if desired, to remove the remaining command.
-
**Clear/Reset All:** Clears all Command Center assignments from all sources in the current preset.
-
**Label/Color:** (Selectable for any Stomp A or B Footswitch controller.) Lets you relabel any Stomp A or B [**Stomp Footswitch Mode**](/en/helix-stadium/live/top-panel-and-footswitches#0e1bbb7d-6368-4056-89a7-94f3630b5291) label and LED color. See the next section.
### [Customizing-a-Command’s-Label-and-Color] Customizing a Command’s Label and Color
Double-tap an assigned Stomp A or Stomp B controller within the Command Center screen to display the pop-up Action menu (see preceding section).* Here you can customize a Stomp Mode footswitch’s assignment label and/or LED ring color.
1.
Tap the selected Stomp A or Stomp B source. The Action panel opens.
1.
Tap **Label/Color**. A keyboard appears. **Enter the new label.**
1.
**Tap the desired color swatch.** **Auto** matches the default color for the footswitch LED, and **Off** disables the LED.
1.
**When finished, tap ** <IMG a83d9c01_e5c17e93-37c2-49c3-82af-5acda5953fb6 186x72 alt='Done'> **.**
[[panel-content]]
*******Note:** **Preset/Snap, Looper, and Utility** commands do not allow custom labels or colors.
