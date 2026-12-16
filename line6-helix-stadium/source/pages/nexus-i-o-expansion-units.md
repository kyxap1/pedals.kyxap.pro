# NEXUS I/O Expansion Units
## Expand D10
The Line 6^®^ Nexus™ Expand D10 digital I/O expansion unit is sold separately and provides Line 6 Variax^®^ instrument input, 2-channel AES/EBU \
| L6 LINK™ and 8-channel ADAT^®^ optical output, and additional routing options for Helix Stadium family devices. Please check the [**Expand D10**](https://line6.com/expand-d10) product page for availability.
![NEXUS Expand D10 photo.png](NEXUS Expand D10 photo.png)
The Nexus Expand D10
* Connect any JTV^®^, Shuriken™, or Standard Variax guitar to the Variax Digital Interface (VDI) input. Configure Variax settings on the Helix Stadium and save them individually per preset, per snapshot, or globally.
* Send two channels of AES/EBU digital audio at 44.1kHz, 48kHz, 88.2kHz, or 96kHz to an external device.
* Connect up to two [**Line 6 Powercab** ^**®**^](https://line6.com/powercab/) 112+/212+ active guitar speaker systems via L6 LINK to route stereo digital audio and parameter control.
* Send up to 8 channels of ADAT^®^ Lightpipe format digital audio over TOSLINK™ optical at 44.1kHz or 48kHz. Optionally, connect a 2nd Expand D10 unit for a combined 16 channels of ADAT Lightpipe output.^\*^
* Route Showcase Song Tracks 1-8 out individually to the Expand D10 AES/EBU or Optical Outs to an external digital mixer or audio interface.
* Expand D10 connects to all Helix Stadium family processors via the Cat6 cable NEXUS port.
^**\***^**Note:**When two Expand D10 units are connected, 8 stereo ADAT Lightpipe outputs are available. When two Expand D10 units are connected, the Variax input and AES/L6 LINK outputs are disabled on both Expand D10 units.
### Expand D10 Front Panel
![The Expand D10 Front panel](Expand D10_FrontAnnotated.png)
![Item 1](01.png) **Status LED:** The LED illuminates solid or flashes in different colors to indicate the Expand D10's connectivity status with the Helix Stadium host device, as listed below.
* ![solid purple LED](Nexus Purple LED.png) **Purple:** Connected, powered, and communicating properly with the host.
* ![white flashing LED](Nexus White Flashing LED.png) **White, Flashes 3 Times:** Being "pinged" from the Helix Stadium host's **Ping** button (located in the [**Global Settings \> NEXUS Expand section**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#globals-nexus) ).
* ![red flashing LED](Nexus Red Flashing LED.png) **Red, Flashing:** Receiving power, but Expand D10 is currently in an error state. Try disconnecting and reconnecting to the host device.
* ![amber flashing LED](Nexus Amber Flashing LED.png) **Amber, Flashing:** Expand D10's firmware is currently being updated. Do not disconnect Expand D10 from the host device while a firmware update is in progress.
### Expand D10 Rear Panel
![The Expand D10 Rear panel](Expand D10_RearAnnotated.png)
![Item 2](02.png) ![NEXUS Log.png](NEXUS Log.png) **NEXUS - TO HOST and THRU Ports:** Use a Cat6 network cable (included with Expand D10) to connect from the **TO HOST** port to your Helix Stadium's **NEXUS** port for power and all communication with Expand D10.
* To add a 2nd Expand D10, connect the first unit's **THRU** port to the 2nd unit's **TO HOST** port. A 2nd connected Expand D10 provides an additional 8 channels of Optical ADAT Lightpipe output. (Note that the **VARIAX** and **AES/L6 LINK** I/O are not functional on either unit when a 2nd Expand D10 is connected.) Its Optical outputs will appear as **D10B 1/2** , **3/4** , **5/6** , and **7/8** in Helix Stadium menus.
![item 3](03.png) **VARIAX Input Port:** Use a [**Variax Digital Cable**](https://line6.com/store/accessories/) to connect a Variax HD guitar directly to this **Variax Digital Interface** (VDI) port.\* This connection fully powers your Variax guitar; it receives the Variax hex and magnetic pickup signals, plus all control and settings messages (Volume \& Tone knobs, pickup switch, model selection, alt. tunings, etc.) from the guitar. See [**Using the Variax Input**](https://manuals.line6.com/en/helix-stadium/VERSION/nexus-i-o-expansion-units.md#%5BinlineExtension%5DUsing-the-Variax-Input) below.
^**\***^**Note:** Line 6 "Variax HD" instruments are supported. Earlier-version "Variax" instruments may also be functional for audio input when connected to this port, but Line 6 does not officially support their use with Expand D10.
![item 4](04.png) **AES/EBU \
| L6 LINK Output:** Use a 110 Ohm XLR cable up to 50 feet (15.25 meters) in length, specified for digital audio use, to connect to any external device that offers AES/EBU digital audio input (stereo, 44.1kHz, 48kHz, 88.2kHz, or 96kHz). Or connect to the L6 LINK input to Line 6 Powercab 112+ or 212+ active guitar speaker systems to send digital audio + control messages from Helix Stadium. See **Using the** [**AES/EBU \
| L6 LINK** **Output**](https://manuals.line6.com/en/helix-stadium/VERSION/nexus-i-o-expansion-units.md#%5BinlineExtension%5DUsing-the-AES/EBU-or-L6-LINK-Output) below.
![Item 5](05.png) **OPTICAL OUT:** Use an optical TOSLINK™ cable up to 16 feet (4.8 meters) long. An 8-channel ADAT Lightpipe digital audio protocol (24-bit, 44.1kHz or 48kHz) for connecting to external audio gear that offers ADAT Lightpipe input, such as audio interfaces or digital mixers. See [**Using the Optical Output**](https://manuals.line6.com/en/helix-stadium/VERSION/nexus-i-o-expansion-units.md#%5BinlineExtension%5DUsing-the-Optical-Output) below.
![Item 6](06.png) **USB Port:** Provided for future use only.
## Expand D10 Global Settings
The Helix Stadium Global Settings screen displays your connected NEXUS expansion devices in its right sidebar. When Expand D10 unit(s) are connected, tap the device in the sidebar to select it and display its Global Settings parameters, as shown below. The use of these settings is described in each of the following applicable sections. Please also see the [**Global Settings \> NEXUS - Expand D10 Settings**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#globals-nexus) for descriptions.
![Globals_ExpandD10 Settings.png](Globals_ExpandD10 Settings.png)
Global Settings - NEXUS Expand D10 is selected
**Note:** Up to two Expand D10 units can be connected. The first unit in the chain appears named as "Expand D10A," as shown above. The second unit appears named as "Expand D10B."
## Using the Variax Input
Line 6 Variax HD guitars feature special electronics that model the sound of other specific guitars and instruments and allow instant retuning of each string. With the addition of a NEXUS Expand D10, Helix Stadium and Variax work together in powerful and flexible ways:
* Store your selected Variax model, tuning, and/or volume and tone knob positions with your Helix Stadium preset or snapshot and recall them instantly.
* Toggle between Variax models and/or tunings via footswitch, snapshot, or MIDI CC.
* Assign the Variax Volume and Tone knobs to work as assignable controllers to remotely adjust Helix Stadium amp and effects parameters (see [**Bypass and Controller Assignment**](https://manuals.line6.com/en/helix-stadium/VERSION/bypass-and-controller-assign.md)), and to send MIDI CC messages (see [**Command Center)**](https://manuals.line6.com/en/helix-stadium/VERSION/command-center.md).
* Split Variax modeled and magnetic pickup signals, process them separately through independent amp/effects signal paths, and mix or route them to different Helix Stadium outputs.
* Power the Variax modeling engine via the VDI (Cat5 Variax Digital or Ethercon) cable, eliminating the need for the Variax guitar's removable battery.
![Variax Standard guitar.png](Variax Standard guitar.png)
The Variax Standard guitar
**To use a Variax with the Expand D10 and Helix Stadium host device, follow these steps.**
![Setup_D10_Variax In.png](Setup_D10_Variax In.png)
Connecting a Variax guitar's VDI output to Expand D10's VARIAX Input
1. Connect from your Variax guitar's VDI jack to the Expand D10 **VARIAX** input using a Cat5 Variax Digital or Ethercon cable.
2. Connect from Expand D10's **TO HOST** port to your Helix Stadium device's **NEXUS** port using the included Cat5 Ethernet cable.
3. To use the connected Variax guitar in a Helix Stadium preset, tap the Input block for the desired path and select **Variax**, as shown below.
![Input Block-Variax.png](Input Block-Variax.png)
Selecting Variax for an Input block
**Note:** With the **D10 Variax** input option, the Input block receives the Model or Magnetic pickup signal, depending on the Variax guitar's Model knob's Output Mode switch setting. This Model/Magnetic Output mode selection is saved and recalled with the preset when you set the **Variax Settings** parameter to **Per Preset** (and its mode remains unchanged when set to **Global**).
Alternatively, you can select an Input block's **D10 Variax Mags** option to receive only the Magnetic pickup signal from the Variax's VDI output (regardless of the guitar's Model knob Model/Magnetic Output Mode state). When you select this **D10 Variax Mags** option, the Input block provides **Trim** and **Gate** settings, similar to the Instrument type input. This allows you to set two Input blocks in a Helix Stadium preset with one for the Variax Model and the other for the Variax Mags output, and configure each with its own individual signal path.
*
* As another option, you can connect a Variax guitar's analog, magnetic pickup-only 1/4" output directly to a Helix Stadium **Instrument** input and use it like any other electric guitar. You don't need an Expand D10 for this type of connection.
4. Use your onboard Variax controls (Selector knob, Volume/Tone knobs, Pickup selector), or select the Input block and access these settings specific to your connected Variax on Helix Stadium. When you save the current Helix Stadium preset, the Variax settings are also saved globally, per preset, or per snapshot. See the following **Input block - D10 Variax Settings** for details.
**Tip:** A Variax guitar's Volume and Tone knob can also be assigned or "learned" to control your preset blocks' parameters, much like using an external expression pedal controller. See [**Bypass and Controller Assignment**](https://manuals.line6.com/en/helix-stadium/VERSION/bypass-and-controller-assign.md) for details.
Click to Show/Hide the Input \> D10 Variax and D10 Variax Mags Settings...
To follow are all parameters available for a Helix Stadium - Input block when D10 Variax is selected as its input type. Note that if the D10 Variax Mags input type is selected, only the Trim, Gate, Threshold, and Decay parameters are available.
### Input Block - Variax Settings
The following Input block settings appear when using your Helix Stadium's Input block - **Variax** input. The signal received on the D10 VARIAX input port from the Variax's VDI output is determined by the guitar's on-board Model/Magnetic knob switch. Note that all "Variax" named settings in the following table are only applicable to the Variax Model signal.
**Tip:** The **Don't Force** option, offered on the **Variax Model** , **Variax Volume Knob** , and **Variax Tone Knob** is provided for the case where you don't want the Variax guitar's Model/Volume/Tone value changed by Helix Stadium when a different preset is recalled. Save these settings with the **Don't Force** option selected accordingly in your presets.
| **Input - Variax Parameter** ![Variax Input Icon](Variax Input Icon.png)
| **Notes**
| **Trim**
| Adjusts the input level, from -24.0 to +6.0dB.
| **Gate**
| Enables/disabled the Noise Gate. Use the following Threshold and Decay settings to adjust the Gate.
| **Threshold**
| (Disabled if **Gate** parameter is set to "Off.") Sets the input level where the Gate closes. Signals above this Threshold are unaffected by the Gate; signals below it are attenuated.
| **Decay**
| (Disabled if **Gate** parameter is set to "Off.") Sets how quickly the Gate closes and attenuates the signal after the input level drops below the threshold.
| **Variax Settings**
| When set to **Per Preset**, all of the following Variax parameter settings (including the Variax's local model knob - Variax Model/Magnetic Output Mode state) are saved and recalled individually with the Helix Stadium preset. When set to **Global**, this provides complete manual control over all Variax functions, regardless of what Variax settings you may have saved within your Helix Stadium preset. Note that each of the following settings' name labels will reflect the selected "**Preset** " or "**Global**" mode.
| **(Preset/Global) Variax Model**
| Selects the Variax model and its pickup position setting. Also updates when turning the Variax's local Model knob. When set to **Don't Force**, Helix Stadium does not affect the Variax guitar's model and pickup position setting.
| **(Preset/Global) Variax Volume Knob**
| Adjusts the Variax guitar's Volume knob value. Also updates when moving the Variax guitar's Volume knob. When set to **Don't Force**, Helix Stadium does not affect the Variax guitar's Volume knob value.
| **(Preset/Global) Variax Tone Knob**
| Adjusts the Variax guitar's Tone knob value. Also updates when moving the Variax guitar's Tone knob. When set to **Don't Force**, Helix Stadium does not affect the Variax guitar's Tone knob value.
| **(Preset/Global) Variax Lock Control**
| When set to "Unlocked," the Variax's local Tone knob, Volume knob, and Pickup toggle switch remain active. You can choose the individual Volume or Tone knob or Pickup Selector switch, or a combination of these items to "lock" them. When locked, the selected Variax's local knobs and/or switch no longer control the local guitar functions, and their values are determined by the Helix Stadium's **Per Preset** or **Global** V**ariax Settings**. Locking these functions prevents you from accidentally changing them via the Variax local control. It is also helpful to lock the local Volume and Tone knobs if you are using them as Controllers assigned to remotely control other Helix Stadium parameters in your preset. **NOTE:**When using the Variax Model output mode (press the Variax's Model knob to change between its Variax Model and Magnetic modes): * When any of the Volume, Tone or Pickup Selector controls are locked via the **Variax Lock Control** parameter, changing the Variax guitar's Model Encoder knob automatically always resets all to "Unlocked." * When using the Variax Magnetic output mode, the Volume, Tone, and Pickup switch functions remain unlocked when the **Variax Lock Control** parameter is enabled.
| **(Preset/Global) Variax Tuning**
| When this Helix Stadium parameter is set to **Custom** , the following **String 6-1** pitch adjustment settings are adjustable, allowing you to set the tuning for each individual string. Note that turning the Variax's local Tuning knob when this Helix Stadium **Variax Tuning** parameter is set to **Custom** automatically changes to **Don't Force** to allow the Variax's local tuning to be used.
| **(Preset/Global) String 6** **Low E**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String 5** **A**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String 4** **D**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String 3** **G**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String 2** **B**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String 1** **High E**
| (All the following String 6-1 pitch adjustment settings are disabled when the **Variax Tuning** parameter is "**Off**." To create an altered tuning, choose the number of half-steps (semi-tones), from -12 to +12, to raise or lower the pitch of the individual string relative to its actual pitch. The note labels displayed assume the Variax is in standard tuning (E, A, D, G, B, E at A440 Hz).
| **(Preset/Global) String Level 6**
| Attenuates the volume levels individually per string, if needed.
| **(Preset/Global) String Level 5**
| Attenuates the volume levels individually per string, if needed.
| **(Preset/Global) String Level 4**
| Attenuates the volume levels individually per string, if needed.
| **(Preset/Global) String Level 3**
| Attenuates the volume levels individually per string, if needed.
| **(Preset/Global) String Level 2**
| Attenuates the volume levels individually per string, if needed.
| **(Preset/Global) String Level 1**
| Attenuates the volume levels individually per string, if needed.
### Input Block - Variax Mags Settings
The following Input block settings appear when using the Input block - D10 Variax Mags input option. This option will receive only the guitar's Magnetic pickup signal via the VDI connection to the Variax, regardless of the state of the Variax's onboard Model/Magnetic knob switch.
*
* When utilizing the Variax guitar's Magnetic output mode, the Volume, Tone, and Pickup switch functions remain unlocked when the **Variax Lock Control** parameter is enabled. This allows you to freely use the guitar's controls when in the Magnetic pickup output mode, while keeping the Modeled settings still "locked" if you prefer them to remain unchanged when you toggle back to Model output.
| **Input - Variax Mags Parameter** ![Variax Mags Input Icon](Variax Mags Input Icon.png)
| **Notes**
| **Trim**
| Adjusts the input level, from -24.0 to +6.0dB.
| **Gate**
| Enables/disabled the Noise Gate. Use the following Threshold and Decay settings to adjust the Gate.
| **Threshold**
| (Disabled if **Gate** parameter is set to "Off.") Sets the input level where the Gate closes. Signals above this Threshold are unaffected by the Gate; signals below it are attenuated.
| **Decay**
| (Disabled if **Gate** parameter is set to "Off.") Sets how quickly the Gate closes and attenuates the signal after the input level drops below the threshold.
**Note:**The Line 6 Variax Workbench software is not supported using a Variax connected to Helix Stadium via Expand D10.
## Using the AES/EBU or L6 LINK Output
The **AES/EBU \
| L6 LINK** output can be used for routing Helix Stadium's digital stereo output directly to external gear that supports AES/EBU digital input, or to Line 6 Powercab Plus powered speaker units, which offer L6 LINK audio + control input.
### Using the AES/EBU Output
To use Expand D10's AES/EBU output to send its digital audio signal to an external AES/EBU device, follow these steps:
![Setup_D10_AES-Out.png](Setup_D10_AES-Out.png)
Connecting Expand D10's AES/EBU output to an audio interface
1. Connect your guitar or bass to Helix Stadium's Instrument input as usual. Optionally, connect a Variax to Expand D10's **VARIAX** input (see preceding [**Using the Variax Input**](https://manuals.line6.com/en/helix-stadium/VERSION/nexus-i-o-expansion-units.md#using-variax) section).
2. Connect from Expand D10's **TO HOST** port to your Helix Stadium device's **NEXUS** port using the included Cat5 Ethernet cable.
3. Connect from Expand D10's **AES/L6 LINK** output to the **AES/EBU** input on your external device (audio interface, digital mix console, etc.) using a 110 Ohm XLR cable, designed for digital audio use.
4. Go to your Helix Stadium device's [**Global Settings \> NEXUS - Expand D10**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md) settings.
![Global Settings - Expand D10.png](Global Settings - Expand D10.png)
Helix Stadium XL Global Settings - Expand D10 selected
* Set the **AES/L6 LINK Out Source** parameter to **Direct Out** as shown above if you want to set any Helix Stadium preset Output blocks to use this AES output. See illustration below for setting an Output block for AES/EBU output.
![Output Block-AES-EBU.png](Output Block-AES-EBU.png)
Selecting AES-EBU output for an Output block
* Alternatively, set to the **Matrix 1/4"** , **XLR** , or **Phones** Out Source option you want to have the AES output mirror the respective Matrix Mixer layer's output signal. (The Matrix 1/4" out is selected as the initial default---when one of these **Matrix** options is selected, the **D10A AES/L6 LINK** output is not selectable as a preset output block option.) These **Matrix** options allow your presets to still use the analog **1/4"** /**XLR** /**Phones** output blocks, and additionally route a copy of the desired Matrix layer output signal to a different external device via the D10 AES digital XLR output, such as to the front-of-House mixer, audio interface, etc.
* Use the **AES/EBU Level**parameter to trim its output level, if needed.
* Set the **AES/EBU Sample Rate** parameter to desired rate (44.1kHz, 48kHz, 88.2kHz, or 96kHz - note that changing this AES/EBU sample rate also changes the Optical out sample rate, and vice versa). Your external AES/EBU device needs to be set to the same sample rate that you select here, and/or set to follow Helix Stadium/D10 as the Clock device.
**Note:**The AES/EBU digital audio format is a different protocol than S/PDIF. If your external device supports S/PDIF input or output (which typically utilize coaxial, RCA-type connections), you can use the S/PDIF connections on Helix Stadium or Helix Stadium XL. These Stadium S/PDIF connections do not require the use of a NEXUS Expand device. Alternatively, there are AES/EBU-to-S/PDIF (XLR-to-RCA connector) adapters/converters available from pro audio retailers that can be used. Please refer to your external device's documentation for its requirements and settings.
### Using the L6 LINK Output
Expand D10's XLR **AES/L6 LINK** out can be used for sending L6 LINK audio plus remote control output to the L6 LINK input of up to two, series-connected Line 6 [**Powercab Plus**](https://line6.com/powercab/) active guitar speaker systems, providing customizable control from Helix Stadium, globally or per preset. Different mono and stereo configurations are available, depending on the type and number of Powercab Plus units connected, as covered in the following **Powercab Hookup Configurations** section.
To connect to one or more Powercab 112+ or 212+ units, use the following steps.
![Setup_D10_Powercabs_white_black.png](Setup_D10_Powercabs_white_black.png)
Connecting Powercab Plus power speaker units via L6 LINK
1. Connect your instrument to Helix Stadium. (Optionally, connect a Variax guitar to the Expand D10's **VARIAX** Input.)
2. Connect a Cat6 Ethernet cable from the Helix Stadium **NEXUS** port to the Expand D10 **TO HOST** port.
3. Connect a 110-Ohm XLR cable from the Expand D10 **AES/L6 LINK Output**to a Powercab 112+ or 212+ unit's **L6 LINK Input**.
* Optionally, connect a 110-Ohm XLR cable from the first Powercab 112+ or 212+ unit's **L6 LINK Ouput**to a 2nd Powercab 112+ or 212+ unit's **L6 LINK Input**. See the following [**Powercab Hookup Configurations**](https://manuals.line6.com/en/helix-stadium/VERSION/nexus-i-o-expansion-units.md#powercab-hookups) for examples of the possible setups.
4. On your Helix Stadium device, go to its [**Global Settings \> NEXUS - Expand D10**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md) settings. Select the **Expand D10A** device icon in the right sidebar to access its settings.
![Global Settings - Expand D10.png](Global Settings - Expand D10.png)
Helix Stadium XL Global Settings - Expand D10 selected
1. Set the **AES/L6 LINK Out Source** parameter to **Direct Out** if you want to set any Helix Stadium preset Output blocks to this **L6 LINK** output. See illustration below for setting an Output block to "**D10A AES/L6 LINK**" for L6 LINK output to Powercab.
![Output Block-L6 LINK.png](Output Block-L6 LINK.png)
Selecting L6 LINK output for an Output block
Alternatively, set to the **Matrix 1/4"** , **XLR** , or **Phones** Out Source option you want to have the **L6 LINK** output mirror its same output signal. (Note that the initial default setting is **Matrix 1/4"** - when one of these **Matrix** options is selected, the **D10A AES/L6 LINK** output is not selectable as a preset output block option.) These **Matrix** options allow your presets to still use its analog **1/4"** /**XLR** /**Phones** output blocks, and route a copy of the desired Matrix layer output to the **D10 AES/L6 LINK** digital XLR output.
*
* Note that the **AES/EBU Level** and **AES/EBU Sample Rate** parameters are not functional with an active L6 LINK - Powercab connection (these settings are "fixed" as 0.0 dB and 48 kHz for Powercab).
2. With the **D10A AES/L6 LINK** Output block selected, adjust the Powercab parameters as desired, as described in the following Powercab Control Settings. Please also refer to the [***Powercab Plus Pilot's Guide***](https://line6.com/support/manuals/) for details on its settings and functionality.
Click to Show/Hide the Output \> D10 AES/L6 LINK Powercab Control Settings...
| **D10A AES/L6 LINK Parameter** ![NEXUS Input Icon](NEXUS Input Icon.png)
| **Description**
| **Pan**
| Controls the balance between the Output's left and right channels. When set to Left 100, signal is only heard from the left output channel; when set to Right 100, signal is only heard from the right output channel.
| **Level**
| Sets the overall level of the Output block.
| **Powercab Remote**
| Determines the behavior for other Powercab settings sent to your connected Powercab Plus unit(s). (Note that audio is still sent from the AES/L6 LINK port regardless of the selected setting.) * **Off:** No Powercab Remote settings are sent. ***IMPORTANT!****This is a Global Setting.* When Off, Powercabs receive no commands and do not change. * **Preset:**All Powercab Remote settings are stored with the current preset and sent upon load of the preset. * **Global:** All Powercab Remote settings are sent, with all settings remaining the same, regardless of the current Helix Stadium preset loaded.
| **Powercab Mode**
| Determines the Powercab mode: **Flat** , **Speaker** , or **User IR**. Note that some of the following Powercab settings will change or become disabled depending on the Mode selected here. See the following descriptions.
| **Flat Voicing**
| When **Powercab Mode** is set to **Flat** , this determines the Powercab's speaker Voicing type: **FRFR** , **LF Flat** , or **LF Raw**.
| **Speaker Select**
| Determines which Powercab unit(s) you want to control via the following "Speaker" settings: Powercab 1, Powercab 2, or both simultaneously (1+2 Link). Normally, you should leave this set to 1+2 Link, which edits both Powercabs simultaneously. Note that with Powercab 212 Plus, Powercab 1 targets the left speaker in each (or both) amp(s), and Powercab 2 targets the right speaker in each (or both) amp(s). Subsequent **Speaker \[1, 2, 1+2\]** settings' labels change to reflect which (or both) speaker is in focus for editing.
| **Speaker \[1, 2, 1+2\] Type**
| When **Powercab Mode** is set to **Speaker**, this determines the Powercab speaker model.
| **Speaker \[1, 2, 1+2\] DI Mic**
| When **Powercab Mode** is set to **Speaker**, these determine the determines the Powercab mic model used on Powercab's XLR DI output(s) and the mic's its distance position from the speaker.
| **Speaker \[1, 2, 1+2\] Mic Dist**
| When **Powercab Mode** is set to **Speaker**, these determine the determines the Powercab mic model used on Powercab's XLR DI output(s) and the mic's its distance position from the speaker.
| **Speaker \[1, 2, 1+2\] User IR**
| When **Powercab Mode** is set to **User IR**, this determines the User IR used on the Powercab(s) by selecting the memory location (0\~127) of the Powercab's internal User IR library.
| **Speaker \[1, 2, 1+2\] Low Cut**
| When **Powercab Mode** is set to **Speaker** or **User IR** **Mode** , configures the Low Cut EQ applied: **Off** or **20Hz\~500Hz**.
| **Speaker \[1, 2, 1+2\] High Cut**
| When **Powercab Mode** is set to **Speaker** or **User IR** **Mode** , configures the High Cut EQ applied: **500Hz\~20kHz** or **Off**.
| **Speaker \[1, 2, 1+2\] Level**
| Configures the volume trim applied, from -60dB to +6dB. ***IMPORTANT!*** There are different default level values loaded, depending on the selected **Powercab Mode:** * **Flat Mode Default:**0.0dB (unity) * **Speaker Mode Default:**-15.0 dB * **User IR Mode Default:**-18.0 dB
| **Speaker 1+2 Color**
| When **Powercab Mode** is set to **Speaker** or **User IR** **Mode** , determines the LED ring color on any connected Powercab(s): **Auto** , **color choice** , or **Off**.
**Note:**Powercab Plus devices require firmware v2.00 or later for L6 LINK functionality.
The discontinued Line 6 DT50™ and DT25™ amplifiers and StageSource™ powered speakers are not officially supported for L6 LINK connectivity with Helix Stadium. However, these products may receive audio when connected via Expand D10's AES/L6 LINK output.
### Powercab Hookup Configurations
The descriptions below show all four supported configurations of Stadium with Powercab 112 Plus or Powercab 212 Plus over L6 LINK. Note that in all configurations, the mono or stereo L6 LINK audio routing is not changed by the Helix Stadium **Speaker Select** settings or control parameters. But you can change individual "Speaker" properties via the Helix Stadium settings, and adjust Stereo Width and other options locally on your Powercab units for more options. See the [***Powercab Plus Pilot's Guide***](https://line6.com/support/manuals/) for details.
Click to Show/Hide the Powercab Hookup Configurations...
#### One Powercab 112 Plus
Helix Stadium sends a mono signal to the single Powercab speaker driver. Set the **D10 AES/L6 LINK** Output block \> **Speaker Select** to either **Speaker 1** or **Speaker 1+2** to route the Powercab control settings to its single speaker.
![Setup_D10_Powercabs_ONE112Plus.png](Setup_D10_Powercabs_ONE112Plus.png)
L6 LINK - One Powercab 112 Plus connected
#### Two Powercab 112 Plus Units
In this configuration, the output is stereo; Helix Stadium sends the left signal to the first Powercab 112 Plus and the right signal to the second 112 Plus. The **D10 AES/L6 LINK** Output block \> **Speaker Select** can be used to route the Powercab control parameters for each 112 Plus individually (via the **Speaker 1** or **Speaker 2** setting) or both 112 Plus speakers as linked (via the **Speaker 1+2**setting).
![Setup_D10_Powercabs_TWO112Plus.png](Setup_D10_Powercabs_TWO112Plus.png)
L6 LINK - Two Powercab 112 Plus units connected
#### One Powercab 212 Plus
In this configuration, the output is stereo; Helix Stadium sends the left signal to the Powercab 212 Plus' left speaker driver and the right signal to its right speaker driver. The **D10 AES/L6 LINK** Output block \> **Speaker Select** can be used to route the control parameters for each speaker individually (via the **Speaker 1** or **Speaker 2** setting) or both speakers as linked (via the **Speaker 1+2**setting).
![Setup_D10_Powercabs_ONE212Plus.png](Setup_D10_Powercabs_ONE212Plus.png)
L6 LINK - One Powercab 212 Plus connected
#### Two Powercab 212 Plus Units
Helix Stadium sends the left signal to the first Powercab 212 Plus unit (both speaker drivers) and the right signal to the second 212 Plus unit (both speaker drivers). The **D10 AES/L6 LINK** Output block \> **Speaker Select** can be used to route the control parameters for each 212 Plus unit as follows:
* Select **Speaker 1** to access the left Speaker on each 212 Plus unit simultaneously.
* Select **Speaker 2**to access the right Speaker on each 212 Plus unit simultaneously.
* Select **Speaker 1+2**to access both Speakers on both 212 Plus units simultaneously.
![Setup_D10_Powercabs_TWO212Plus.png](Setup_D10_Powercabs_TWO212Plus.png)
L6 LINK - Two Powercab 212 Plus units connected
## Using the Optical Output
The Expand D10 **OPTICAL** output provides 8-channel digital audio output using the ADAT Lightpipe format (24-bit, 44.1kHz or 48kHz). Connect a TOSLINK optical cable up to 16 feet (4.8 meters) long from the OPTICAL out to the Optical input on external devices that support this format, such as a digital mix console, audio interface, digital audio converter (DAC), or recording unit. By connecting an 2nd Expand D10 (using a Cat6 network cable from its **TO HOST** port to the first Expand D10's **THRU** port), an additional set of 8 channels are available for a total of 16 audio channels that can be used simultaneously.
To connect to the Expand D10 OPTICAL outputs to external gear, use the following steps.
![Setup_D10_Powercabs_OpticalOut.png](Setup_D10_Powercabs_OpticalOut.png)
Connecting to an external digital audio device via OPTICAL outputs
1. Connect a Cat6 Ethernet cable from the Helix Stadium **NEXUS** port to the Expand D10 **TO HOST** port. The connected Expand D10's Inputs and Outputs will appear in Helix Stadium's menus as "**D10A**."
* If you are to be using a 2nd Expand D10 unit, additionally connect a Cat6 Ethernet cable from the first Expand D10's **THRU** port to the 2nd unit's **TO HOST** port. The front purple LED should be solidly lit on both Expand D10 units to indicate they are connected. This 2nd Expand D10's four available stereo outputs appear in Helix Stadium's menus as "**D10B Optical \[x/x\]**." All I/O other than Optical outputs are non-functional when a 2nd D10 is connected.
2. Connect a TOSLINK optical cable from the Expand D10 **OPTICAL**portto an external device's TOSLINK/ADAT Lightpipe input.\* This connection provides 8 channels of digital audio output to the external device.
^**\***^**Note:**Your external device must support the standard ADAT Lightpipe protocol for its TOSLINK jack. Some devices offer a S/PDIF type TOSLINK optical input. Although both protocols use the same physical TOSLINK fiber optic connectors and cables, they have different requirements. Expand D10's OPTICAL output supports only ADAT Lightpipe. (Helix Stadium and Helix Stadium XL devices offer S/PDIF Input and Output via their rear panel coaxial, RCA-type jack, without the need for a NEXUS expander unit.)
3. On your Helix Stadium device, go to its [**Global Settings \> NEXUS - Expand D10**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md) settings. Select the **Expand D10A** device icon in the right sidebar to access its settings., and set the **Optical Sample Rate** parameter to **48kHz** or **44.1kHz** as needed. The sample rate on your external device should always be set to the same sample rate, and/or set to follow Helix Stadium/D10 as the Clock source. (Note that this Optical Sample Rate is the only parameter in the Expand D10 Global Settings Inspector that affects the Optical output.)
![Global Settings - Expand D10.png](Global Settings - Expand D10.png)
Helix Stadium XL Global Settings - Expand D10 selected to access its Optical Sample Rate setting
3. To route a Helix Stadium preset's output to the Optical outputs, tap the desired path's Output block(s) and select any **D10A** or **D10B Optical**stereo output, as shown below. For any Optical output, you can adjust the parameters available in the Helix Stadium Inspector.
![Output Block-Optical.png](Output Block-Optical.png)
Setting a preset's Output block to route to an Optical output
4. Once an Output block is assigned to a stereo Optical output, tap the Output block to access its Pan and Level parameters in the Helix Stadium Inspector.
![Output Optical Parameters.png](Output Optical Parameters.png)
An Output block - D10 Optical output's parameters
| **Output - D10 Optical Parameter** ![NEXUS Input Icon](NEXUS Input Icon.png)
| **Notes**
| **Pan**
| Adjusts the left/right channel balance
| **Level**
| Adjusts the output level from -120.0dB to +20.0dB (0.0dB is unity)
5. **Showcase Song - Direct Out:** Helix Stadium's Showcase Song playback is always routed to the Matrix Mixer, allowing you to configure the analog 1/4", XLR, and Phones layers to each have their own mix. Additionally, you can route Showcase Songs' Tracks 1-8 individually to the **D10A** or **D10B Optical** outputs, such as to send to an external digital mixer or recorder. Use the Global Settings - **Song Track Direct Out 1\~8** parameters to choose any Helix Stadium stereo **Send** , or Expand D10 stereo **AES/EBU** or **Optical** output per track, as shown below. See the [**Global Settings \> Songs**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#globals-songs) section for additional details.
![Global Settings Track Direct Outs.png](Global Settings Track Direct Outs.png)
The Global Settings - Track Direct Outs (page 1 of 2)
