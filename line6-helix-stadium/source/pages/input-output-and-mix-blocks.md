 Breadcrumbs
# [] Inputs, Outputs, FX Loops, Splits, and Merge
Although they may not seem as exciting as amps or effects, Input, Output, FX Loop, Split, and Merge blocks are integral to the sound and performance of your presets. Use these blocks to properly gain stage your levels, create parallel routings, incorporate your favorite external pedals, implement switchable alternate signal paths, and more. Refer to [**Signal Path Routing**](/en/helix-stadium/live/signal-path-routing) for additional details. <IMG f83c173a_Block_IO_Inst1-2_Signal-Clip.png 324x74 alt='Block_IO_Inst1-2_Signal-Clip.png'> Input and Output blocks with signal present (green) and clipped (red)
Input and Output blocks appear green to indicate a signal is present, and red if the signal is clipping (overloading). If clipping is indicated, reduce the signal level of your source instrument, the Input or Output block’s Trim or Level parameters, the effect and amp blocks' levels, or try adjusting the [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) options that affect levels for the Inputs and Outputs in use. Clipping should be avoided to keep your signal free of unwanted distortion.
## [Input-Blocks] Input Blocks
By default, all presets, even “empty” New Presets, include at least one Input block (at the left of Path 1A), but each preset can have up to four Input blocks (one each for Path 1A, 1B, 2A, and 2B).
### [Selecting-an-Input] Selecting an Input
1.
**From the Home > Edit screen, tap an existing Input block ** <IMG 59922809_Block_IO_Inst1.png 62x74 alt='Block_IO_Inst1.png'> **.** The Input’s source appears in the inspector header; **turn the Lower Knob to change the Output. Tap its name in the inspector header to open the Input List** (below left)**.**
1.
**Alternatively, tap an empty Input block ** <IMG f4d3a136_EmptyInputBock.png 53x52 alt='EmptyInputBock.png'> ** to select it.** Available Inputs appear in the inspector (below right). <IMG 056a9f7a_Stadium_InputList.jpg 577x361 alt='Stadium_InputList.jpg'> Model List > Input <IMG 86a8687f_Inspector%20None%20Input.png 640x91 alt='Inspector None Input.png'> Quick input selector (None input block selected on the Home > Edit screen)
[[panel-content]]
**Tip:** Within an empty New Preset, only the main Path 1A and Path 2A are shown. You can also create Paths 1B and 2B as parallel paths, each with its own Input block. See [**Serial vs. Parallel Path Routing**](/en/helix-stadium/live/signal-path-routing).
| |
**Input** |
**Description**
| | <IMG 1c2fe802_Block_None_IO.png 62x74 alt='Block_None_IO.png'>
**None** |
Disables (mutes) the input block on that path.
| | <IMG ace13eeb_Block_IO_Inst_All.png 210x74 alt='Block_IO_Inst_All.png'>
 <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> **Instrument 1, Instrument 2, Instrument 1+2** |
Helix Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> has separate Instrument 1 and Instrument 2 inputs. Helix Stadium has a single Instrument input. Connect your guitar, bass, electric violin, electric nose flute, etc.
Instrument 1+2 receives the signal from both jacks simultaneously. Note that Instrument 1+2 offers independent parameters, which allow you to connect either two separate instruments or to enable **StereoLink** for connecting one stereo instrument.
| | <IMG bebc3522_Block_IO_Mic.png 62x75 alt='Block_IO_Mic.png'>
**Mic** |
Receives the signal from the XLR Mic In jack. Overall mic gain is adjusted from [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) **> Mic In Gain**.
**Note:** 48V phantom power may be required for some studio microphones and can be enabled from [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) **> Mic In Phantom**.
| | <IMG 26034238_Block_IO_SPDIF.png 62x74 alt='Block_IO_SPDIF.png'>
**S/PDIF** |
Receives the signal from the stereo S/PDIF digital input, where you can connect the S/PDIF output from external gear to route its digital signal into Helix Stadium. Set the [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** S/PDIF Sample Rate** to match that of your source’s S/PDIF sample rate.
**NOTE:** Only one digital Input can be used in a preset at the same time.
| | <IMG 345a5072_Block_IO_Return.png 62x74 alt='Block_IO_Return.png'>
**Return 1, Return 2, Return 1-2**
 <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> **Return 3, Return 4, Return 3/4** |
Returns 1 and 2 (and with Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> , Return 3 and 4) can act as additional mono input blocks. Returns 1/2 (and with Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> , Return 3/4) can act as additional stereo input blocks for processing keyboards, drum machines, or even other multieffects. If a Return or FX Loop processing block exists in the preset, the utilized Return input will be grayed out and unavailable. See [**FX Loop, Send, and Return Blocks**](/en/helix-stadium/live/input-output-and-mix-blocks#input-sendreturn) below.
**Note:** Returns 1/2 (Helix Stadium) or Returns 3/4 (Helix Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> ) can be repurposed (via [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) > Return 1/2 [3/4] Type) as an always-on **Aux In** for monitoring a Front Of House feed, media player, or stage mixer.
| | <IMG b137e02c_Block_IO_USB.png 62x74 alt='Block_IO_USB.png'>
**USB 3/4, USB 5/6, USB 7/8 ** |
USB inputs 3/4, 5/6, and 7/8 can all be used for stereo USB audio inputs for your connected computer’s DAW software. See [**USB Audio**](/en/helix-stadium/live/usb-audio).
Helix Stadium also receives input from USB 1/2, but it’s dedicated to monitoring stereo USB audio from your computer, with the USB 1/2 input unprocessed by any of the current preset’s processing blocks. As such, USB 1/2 is not available as a selectable Input block source.
## [Input-Parameters] Input Parameters
[[panel-content]]
**Note:** Also see the [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings) section for additional parameters.
### [Input->-Instrument-[X]] Input > Instrument [X] Click here to view Input > Instrument [X] settings...
[[expand-body]]
[[panel-content]]
**Note:** Helix Stadium XL has **Instrument 1** and **Instrument 2** inputs, where Helix Stadium has a single **Instrument** input. Therefore, parameter names differ slightly between the two.
| |
**Parameter** |
**Description**
| |
**Inst [X] Input Z** |
Helix Stadium has an impedance circuit on its Instrument Input(s) that affects tone and feel by loading your guitar or bass’s pickups as they would by an effect pedal or amplifier.
When set to **First Block**, the circuit reflects the impedance of the first block, regardless of whether it’s enabled or bypassed. When set to **First Enabled**, the impedance circuit reflects the impedance of the first enabled block on the path.
Or choose a fixed impedance from 10k Ohm to 1M Ohm. A lower value typically results in some high frequency attenuation, lower gain, and an overall “softer” feel. A higher value provides full frequency response, higher gain, and an overall “tighter” feel.
| |
**Inst [X] Pad** |
Set to **Off/Inst** for most guitars, basses, or other instruments. Set to **On/Line** for guitars or basses with very hot active pickups or line level devices such as keyboards, synths, and drum machines. There’s really no rule here; use what sounds best.
**Note: **[**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** > Instrument In [X] Pad** settings can globally override all Input blocks' Pad settings.
| |
**Inst [X] Trim** |
Sets the Instrument [X] digital input level and is used to compensate for overly soft or loud instruments.
**Important!** Setting Trim to a value higher (or lower) than 0.0 dB effectively boosts (or attenuates) your signal into the first block, which may result in a less than accurate response.
| |
**Inst [X] Gate** |
Turns the Input block’s built-in noise gate on and off.
| |
**1 Thresh** |
Sets the noise gate’s Threshold. The gate “opens” when the signal’s level exceeds the Threshold, allowing audio to pass through. The gate “closes” when the signal’s level drops below the Threshold. Adjust Threshold so that only softer, unwanted signals (such as noise or hum) are gated.
| |
**1 Decay** |
Controls the length of time it takes for the open noise gate to close once the signal drops below the Threshold. Increase Decay if you want the gate to gradually lower the signal instead of chopping it off abruptly.
| |
**StereoLink** |
Helix Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> only: When **Off**, Instrument 1 and Instrument 2 parameters are individually adjustable.
When **On**, all Instrument 2 parameters are grayed out and their values echo those of the equivalent Instrument 1 parameters. Instrument 1 is routed hard left, and Instrument 2 is routed hard right.
### [Input->-Mic] Input > Mic Click here to view Input > Mic settings...
[[expand-body]]
[[panel-content]]
**Note:** 48V phantom power may be required for some studio microphones and can be enabled from [**Global Settings > Ins/Outs** **>**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** Mic In Phantom**.
| |
**Parameter** |
**Description**
| |
**Trim** |
Overall mic input gain is set globally from [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** Mic In Gain**. This parameter trims the preset’s mic input level up or down relative to the overall gain.
| |
**Low Cut** |
Applies a low cut (high pass) filter, letting you remove all audio below a certain frequency. May be useful in removing undesirable plosives or excessive proximity effect.
| |
**Gate** |
Turns the Input block’s built-in noise gate on and off.
| |
**Threshold** |
Sets the noise gate’s Threshold. The gate “opens” when the signal’s level exceeds the Threshold, allowing audio to pass through. The gate “closes” when the signal’s level drops below the Threshold. Adjust the Threshold so that only softer, unwanted signals (such as noise or mouth clicks) are gated.
| |
**Decay** |
Controls the length of time it takes for the open noise gate to close once the signal drops below the Threshold. Increase Decay if you want the gate to gradually lower the signal instead of chopping it off abruptly.
### [Input->-Return,-S/PDIF,-and-USB] Input > Return, S/PDIF, and USB Click here to view Input > Return, S/PDIF, or USB settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Trim** |
Sets the input level and is used to compensate for overly soft or loud signals.
| |
**Gate** |
Turns the Input block’s built-in noise gate on and off.
| |
**Threshold** |
Sets the noise gate’s Threshold. The gate “opens” when the signal’s level exceeds the Threshold, to let audio pass through. The gate “closes” when the signal’s level drops below the Threshold. Adjust the Threshold so that only softer, unwanted signals are gated.
| |
**Decay** |
Controls the length of time it takes for the open noise gate to close once the signal drops below the Threshold. Increase Decay if you want the gate to gradually lower the signal instead of chopping it off abruptly.
## [Output-Blocks] Output Blocks
Each preset can have up to four Output blocks (one each for Path 1A, 1B, 2A, and 2B).
By default, Output blocks are set to Matrix (1/4”, XLR, Phones), which means paths are routed to Helix Stadium’s [**Matrix Mixer**](/en/helix-stadium/live/matrix-mixer), where they can be mixed differently for the 1/4”, XLR, and Phones outputs. Alternatively, they can be routed directly to a single stereo output (including 1/4”, XLR, or Phones), bypassing the Matrix Mixer.
### [Selecting-an-Output] Selecting an Output
1.
**From the Home screen, tap an Output block.** The Output appears in the inspector. **Turn the Lower Knob to change the Output.**
1.
**Alternatively, tap its name in the inspector header to open the Output List** (see below)**.** <IMG 8b99b499_Stadium_OutputList.jpg 578x361 alt='Stadium_OutputList.jpg'> Model List > Output
[[panel-content]]
**Tip:** With an empty New Preset, only the main Path 1A and Path 2A are shown. You can also create Paths 1B and 2B as parallel paths, each with its own Output block. See [**Serial vs. Parallel Path Routing**](/en/helix-stadium/live/signal-path-routing).
| |
**Output** |
**Description**
| | <IMG cf9debb5_Block_IO_Matrix.png 62x74 alt='Block_IO_Matrix.png'>
**Matrix (1/4”, XLR, Phones)** |
The path is sent to the [**Matrix Mixer**](/en/helix-stadium/live/matrix-mixer), where it can be mixed independently for the 1/4”, XLR, and Phones outputs. Even if you don’t use the Matrix Mixer, this is still the best option, as it lets you hear the path through all three main outputs simultaneously.
The Output blocks of all Factory Presets (and most Preset Templates) are set to **Matrix (1/4”, XLR, Phones)** by default.
| | <IMG 589c73a9_Block_IO_14Direct.png 62x74 alt='Block_IO_14Direct.png'>
**1/4" Direct** |
The path is routed directly to the 1/4” outputs, bypassing the Matrix Mixer entirely.
| | <IMG 7120ccde_Block_IO_XLR.png 62x74 alt='Block_IO_XLR.png'>
**XLR Direct** |
The path is routed directly to the XLR outputs, bypassing the Matrix Mixer entirely.
| | <IMG d0b69b77_Block_IO_Phones.png 62x74 alt='Block_IO_Phones.png'>
**Phones Direct** |
The path is routed directly to the Phones output, bypassing the Matrix Mixer entirely.
| | <IMG ef3a78e9_Block_IO_Path2.png 62x90 alt='Block_IO_Path2.png'>
**Path 2A, 2B, or 2A+B** |
These Outputs only appear for Path 1A and Path 1B Output blocks and are used to route Path 1 into Path 2. This type of “serial” routing provides an extended signal path where more blocks can be added. See [**Serial vs. Parallel Path Routing**](/en/helix-stadium/live/signal-path-routing).
| | <IMG 26034238_Block_IO_SPDIF.png 62x74 alt='Block_IO_SPDIF.png'>
**S/PDIF** |
If [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** S/DPIF Out** is set to “Direct Out,” the Output is routed directly to the S/PDIF digital output. However, the S/PDIF Out can also be set to reflect the Matrix Mixer’s 1/4”, XLR, or Phones output.
This output’s level and sample rate can be set using [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** S/PDIF Out Level** and **S/PDIF Sample Rate**.
**Note:** Set your receiving device and Helix Stadium to the same S/PDIF sample rate. Your receiving device should also be set to follow Helix Stadium as the “master” S/PDIF device.
| | <IMG 768a7b64_Block_IO_Send.png 62x74 alt='Block_IO_Send.png'>
**Send 1/2**
 <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> **Send 3/4** |
The path is routed directly to Send 1/2 (and/or on Helix Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> , Send 3/4) in stereo. Sends can act as additional device outputs, added anywhere in your preset’s signal path. See [**FX Loop, Send, and Return Blocks**](/en/helix-stadium/live/input-output-and-mix-blocks#input-sendreturn) for details.
| | <IMG b137e02c_Block_IO_USB.png 62x74 alt='Block_IO_USB.png'>
**USB 1/2, USB 3/4, USB 5/6** |
The path is routed directly out USB 1/2, 3/4, or 5/6 in stereo, for routing signals to your computer or mobile devices.
USB Outs 7 and 8 are dedicated for DI recording output, and are not available as an Output block. See [**USB Audio**](/en/helix-stadium/live/usb-audio).
## [Output-Parameters] Output Parameters
[[panel-content]]
**Note:** Also see the [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) section for additional parameters. Click here to view Input > Instrument [X] settings...
[[expand-body]]
| |
**Parameter** |
**Description**
| |
**Pan** |
Controls the balance between the Output’s left and right channels. When set to Left 100, signal is only heard from the left output; when set to Right 100, signal is only heard from the right output.
| |
**Level** |
Sets the overall level of the Output block.
## [Split-and-Merge-Blocks] Split and Merge Blocks
Split and Merge blocks can be added to create parallel or dual paths, which can be very useful for isolating specific effects, creating alternate switchable routings, and more. See [**Serial vs. Parallel Path Routing**](/en/helix-stadium/live/signal-path-routing).
All paths are stereo. When a Split block is added, it splits the signal into Path A and Path B in parallel. When a Merge > Mixer block is added, it mixes Path B back into Path A.
[[panel-content]]
**Note:** The overall output level of the signal is increased slightly for each parallel path added. Adjust the **Level** parameter in the Merge > Mixer block for the desired output level.
### [[mediaInline]-Adding-a-Split-Block] <IMG 3930714c_Block_SplitY.png 72x72 alt='Block_SplitY.png'> Adding a Split Block
1.
**Tap an empty area on Path 1A or Path 2A.**
1.
**Tap Split on the left side of the inspector header.** A Split > Y block is added, and a Path B is created with its own Output block. **Alternatively, drag an existing Amp, Cab, or Effect block down slightly, and it’ll be added to a new parallel path B connecting to Path A with Split > Y and Merge blocks.**
1.
**To change the type of Split, turn the Lower Knob or tap the inspector header to open the Split List (see below):** <IMG bed84633_SplitBlockList.png 640x400 alt='The Split block menu list'> Model List > Split
-
Adding a Split to the left of an existing Merge block on path A automatically joins the existing parallel path.
-
Multiple Split and Merge > Mixer blocks can be added to Path A for several parallel paths, one after the other. For example, say you want the signal to split into parallel Amp blocks, merge into a dual Cab block, and later, split into parallel Delay and Reverb blocks, and then merge again before the Output. There’s a lot of flexibility here.
-
To create a Path B Input block, **drag the Split down to Path B**—or—**clear the Split by swiping it off the screen.**
#### [[mediaInline]-Split->-Y] <IMG 3930714c_Block_SplitY.png 72x72 alt='Block_SplitY.png'> Split > Y
Adding a Split block adds a Split > Y by default. With a Split > Y block, the stereo input signal is sent to stereo Paths A (upper) and B (lower) evenly, but the **Balance A** and **Balance B** parameters can be used to separate the incoming signal into separate left (to Path A) and right (to Path B) channels.
| |
**Parameter** |
**Description**
| |
**Balance A** |
Adjusts the stereo balance (pan) of the signal sent to Path A (upper) and Path B (lower). To split the signal into separate left and right channels, set Balance A to **Left 100** and Balance B to **Right 100**.
| |
**Balance B**
#### [[mediaInline]-Split->-A/B] <IMG 15acf7ff_Block_Split_AB.png 72x72 alt='Block_Split_AB.png'> Split > A/B
Split > A/B allows for tactile control over which path your signal is routed to—Path A (upper) or Path B (lower).
| |
**Parameter** |
**Description**
| |
**Route To** |
Determines the amount of the signal sent to Path A (upper) vs. Path B (lower). When set to “Even Split,” the signal is split evenly between the two stereo paths.
**Tip:** Assign this parameter to a Stomp switch to create an A/B toggle switch, where each press switches between the two paths. Alternatively, assign this parameter to an expression pedal (or MIDI CC) to blend between Paths A and B. See [**Learn Controller**](/en/helix-stadium/live/bypass-and-controller-assign#quick-controller-assign).
#### [[mediaInline]-Split->-Crossover] <IMG 15bed4e5_Block_Split_Crossover.png 72x72 alt='Block_Split_Crossover.png'> Split > Crossover
Split > Crossover splits the incoming signal by frequency, letting you process the high and low frequencies independently. This is especially useful with electric bass, where distortion may be applied only to the high frequencies, allowing the non-distorted low frequencies to pass through.
| |
**Parameter** |
**Description**
| |
**Frequency** |
Determines the crossover point at which your signal is split into high and low frequencies. Any signal above this frequency is sent to Path A (upper); any signal below this frequency is sent to Path B (lower).
| |
**Reverse** |
When **On**, reverses the path assignments (any signal above the crossover frequency is sent to Path B, any signal below the crossover frequency is sent to Path A).
#### [[mediaInline]-Split->-Dynamic] <IMG f973fca3_Block_Split_Dynamic.png 72x72 alt='Block_Split_Dynamic.png'> Split > Dynamic
Split > Dynamic lets you route your signal based on input level or even your playing dynamics. For example, if Path A has Delay and Reverb blocks and Path B has a Distortion, playing softly (or rolling your guitar’s volume knob back) will apply more Delay and Reverb, whereas playing harder (or rolling your guitar’s volume knob up) will lower the Delay and Reverb and add Distortion.
| |
**Parameter** |
**Description**
| |
**Threshold** |
Determines the signal level above which gets routed to Path B. Playing softer (signal below the Threshold) is routed to Path A; playing louder (signal above the Threshold) is routed to Path B.
| |
**Attack** |
Determines how quickly the signal is routed to Path B once reaching the Threshold.
| |
**Decay** |
Determines how quickly the signal returns to Path A once it falls below the Threshold.
| |
**Reverse** |
When **On**, reverses the path assignments (any signal above the Threshold value is sent to Path B, any signal below the Threshold value is sent to Path A).
### [[mediaInline]-Adding-a-Merge-Block] <IMG 9026d69f_Block_Merge.png 72x72 alt='Block_Merge.png'> Adding a Merge Block
The primary purpose of a Merge block is to place it after a Split block to rejoin and mix the Path B signal back with Path A.
1.
**Tap an empty area on Path 1A or Path 2A.**
1.
**Tap Merge on the right side of the inspector header.** A Merge block is added, and a Path B is created with its own Input block (provided a Split block hasn’t already been added to the Merge’s left). **Alternatively, drag an existing Amp, Cab, or Effect block down slightly, and it’ll be added to a new parallel path B connecting to Path A with Split > Y and Merge blocks.**
-
Adding a Merge to the right of an existing Split block on path A automatically joins the existing parallel path.
-
Multiple Split and Merge > Mixer blocks can be added to Path A for several parallel paths, one after the other. For example, say you want the signal to split into parallel Amp blocks, merge into a dual Cab block, and later, split into parallel Delay and Reverb blocks, and then merge again before the Output. There’s a lot of flexibility here.
-
To create a Path B Output block, **drag the Merge down to Path B**—or—**clear the Merge by swiping it off the screen.**
#### [[mediaInline]-Merge->-Mixer] <IMG 9026d69f_Block_Merge.png 72x72 alt='Block_Merge.png'> Merge > Mixer <IMG 1172332e_MergeMixer_Inspector.png 1153x170 alt='MergeMixer_Inspector.png'>
| |
**Parameter** |
**Description**
| |
**A Level** |
Adjusts the output level of Path A (upper).
| |
**A Pan** |
Adjusts the left/right stereo balance of Path A (upper). When set to **Left 100**, only the left signal is passed through; when set to **Right 100**, only the right signal is passed through.
| |
**B Level** |
Adjusts the output level of Path B (lower).
| |
**B Pan** |
Adjusts the left/right stereo balance of Path B (lower). When set to **Left 100**, only the left signal is passed through; when set to **Right 100**, only the right signal is passed through.
| |
**B Polarity** |
Inverts the polarity of Path B. Typically, this should be set to “Normal.”
| |
**Level** |
Adjusts the overall output level of the Merge block.
## [FX-Loop,-Send,-and-Return-Blocks] FX Loop, Send, and Return Blocks
An FX Loop block combines a Send and Return (either mono or stereo) to let you patch your favorite external effects pedals (or rack gear) into your preset’s signal flow. The FX Loop block category also has separate Send and Return blocks (mono or stereo) that let you route out to—or in from—external gear in the middle of a signal path.
[[panel-content]]
**Note:** Multiple instances of the same **Send** can be used more than once in a preset. However, only one instance of the same **FX Loop** or **Return** can be used in a preset.
**Note:** Returns 1/2 (Helix Stadium) or Returns 3/4 (Helix Stadium XL <IMG 9ab26ca7_Icon_XL.png 244x123 alt='Helix Stadium XL Only feature.'> ) can be repurposed (via [**Global Settings > Ins/Outs** >](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) **Return 1/2** [**3/4**] Type) as an always-on **Aux In** for monitoring a Front Of House feed, media player, or stage mixer.
### [Clip-Indicator] Clip Indicator
FX Loop and Return blocks turn red if their input signal is too high (as shown below), at which point you should reduce the level of the preceding Stadium blocks and/or external gear to avoid clipping. <IMG 4d6be275_Block_FXLoop_FXLoopClipped.png 72x74 alt='Block_FXLoop_FXLoopClipped.png'> FX Loop block -clipping
### [[mediaInline]-Adding-an-FX-Loop-Block] <IMG a2631efd_Block_FXLoop_FXLoop.png 64x65 alt='FX Loop block'> Adding an FX Loop Block
1.
**From the Home > Edit screen, tap an empty area on a path where you want to add an FX Loop block.** Categories appear in the inspector.
1.
**Press [>] (or swipe the category buttons) and tap the FX Loop category button.** The Model List opens (see below).
1.
**Tap the desired item to load it. Alternatively, double-tap the desired item to load it ****and**** close the Model List.** <IMG 9b66458a_ModelBroaswer_FXLoop.png 640x400 alt='ModelBroaswer_FXLoop.png'> Model List > FX Loop
[[panel-content]]
**Note:** The FX Loops' input and output level can be changed globally from [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** FX Loop [X] Level**. An FX Loop block’s Send and Return level can further be adjusted individually within your preset using the FX Loop’s Send and Return parameters, as shown in the following tables.
#### [[mediaInline]-FX-Loop->-FX-Loop] <IMG a2631efd_Block_FXLoop_FXLoop.png 64x65 alt='FX Loop block'> ** FX Loop > FX Loop**
| |
**Parameter** |
**Description**
| |
**Send** |
Adjusts the level of the FX Loop’s Send output(s). 0.0 dB is unity gain.
| |
**Return** |
Adjusts the level of the FX Loop’s Return input(s). 0.0 dB is unity gain.
| |
**Mix** |
Blends the FX Loop signal vs. the dry signal passed through the FX Loop block. When set to 0%, the path bypasses the FX Loop completely. When set to 100%, the entire signal is fed through the FX Loop, and no dry-through signal is heard. (This means that if you don’t currently have your external gear connected to the Send & Return jacks, you won’t hear any output signal unless you bypass the FX Loop block!)
When connecting time-based pedals like delays or reverbs, it’s best to leave the pedal’s Mix at 100% and control the amount of the pedal’s effect from the FX Loop block’s Mix knob. This helps minimize phase issues and latency. For pedals like distortion, fuzz, or compression, it’s common to keep the FX Loop block’s Mix knob at 100%, but lowering this value can sometimes provide cool parallel effect sounds.
| |
**Trails** |
When **Off**, the return signal from any external gear is instantly muted when the FX Loop block is bypassed. When **On, **the return signal continues to decay naturally when the block is bypassed, or a different snapshot is selected.
#### [[mediaInline]-FX-Loop->-Send] <IMG 768a7b64_Block_IO_Send.png 62x74 alt='Send block'> FX Loop > Send
| |
** Parameter** |
**Description**
| |
**Send** |
Adjusts the level of the Send’s output(s). 0.0 dB is unity gain.
| |
**Dry Thru** |
Adjusts the level of the dry (unaffected) signal passed through the Send block, independent of the Knob 1 (Send) level. Normally, this should be set to 0.0dB, but when set to -120.0 dB, the Send block can act as an A/B switch, toggling between sending signal to the external device (block enabled) and sending signal through to the next block (block bypassed).
#### [[mediaInline]-FX-Loop->-Return] <IMG 345a5072_Block_IO_Return.png 62x74 alt='Return block'> FX Loop > Return
| |
**Parameter** |
**Description**
| |
**Return** |
Adjusts the level of the Return’s input(s). 0.0 dB is unity gain.
| |
**Mix** |
Adjusts the balance between the Return signal and the dry signal passed through the Return block. When set to 0%, the path bypasses the Return completely. When set to 100%, the entire signal is fed from the Return, and no dry signal is heard.
 /
