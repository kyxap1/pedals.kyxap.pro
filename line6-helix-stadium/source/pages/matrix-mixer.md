# Main Volume/Matrix Mixer
Please check out the video below for an overview of the Main Volume control and Matrix Mixer. Then, consult the sections on this page for additional details.
<https://youtu.be/PHGz4Zy-UVI>
## Main Volume
Helix Stadium's large **Volume knob** controls the level of one output pair at a time (or more than one, if outputs are linked)---1/4", XLR, or Phones.
1. **Press the 1/4"** ![Quarter Inch Out button](Button_QtrInchOut.png) **, XLR** ![XLR Out button](Button_XLROut.png) **, or Phones** ![Headphones Out button](Button_Phones.png) **output button to select which output you want to control.**
2. **Turn the large Volume knob** ![Volume knob](Knob_Volume.png) **.** The Volume panel briefly appears with active metering for the overall signal at the selected output (see below).
![Stadium_VolumePanel_1_1meters.png](Stadium_VolumePanel_1_1meters.png)
Volume panel (1/4" outputs selected)
Worried that someone (or your guitar cable) might bump the Volume knob mid-show? Stop taping it down! Volume knob control can be quickly disabled.
1. **Press and hold the** ***currently lit*** **output button(s) to completely disable Volume knob control.** Turning the Volume knob while it's disabled displays an alert (see below).
2. **Press any output button to re-enable the Volume knob.**
![VolumeDisabled.png](VolumeDisabled.png)
Volume Knob Disabled dialog
## Matrix Mixer
The Matrix Mixer lets you quickly mix the numerous signals going through Helix Stadium. What's more, the 1/4", XLR, and Phones outputs get their own Matrix layer so you can send a completely different monitor mix to, say, the 1/4" outputs feeding your on-stage playback system, the XLR outputs feeding the Front of House console, and the Phones output feeding your In Ear Monitors or drummer. Each Matrix layer provides real-time metering, level, pan, mute and solo control over the 4 stereo paths on the Home \> Edit screen, 8 stereo tracks on the Song screen, Click, Count In, USB In 1/2 (for monitoring your DAW), Bluetooth audio (for jamming along with Apple Music^®^, Spotify^®^, or YouTube™), and Aux In. (Aux In is unavailable unless [**Global Settings \> Ins/Outs \>**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#6c56362d-db33-4eb0-ac46-2d690ec2d73e)**Return 1/2 Type** is set to **Aux In**.) Each Matrix output also gets its own Global EQ.
**Note:** All metering in the Matrix Mixer is "Pre-Fader" (i.e., each meter displays the signal level *before* its channel fader's level is applied).
Further, you can "link" the Stadium outputs so that any two---or all three---outputs are controlled from the same Matrix Mixer layer and main Volume knob. See [**Linking Outputs**](https://manuals.line6.com/en/helix-stadium/VERSION/matrix-mixer.md#linking-outputs) for details.
1. **Press the** ***lit*** **1/4"** ![Quarter Inch Out button](Button_QtrInchOut.png) **, XLR** ![XLR Out button](Button_XLROut.png) **, or Phones** ![Headphones Out button](Button_Phones.png) **output button to open that output's Matrix Mixer.**
2. To view the Matrix Mixer for a different output, **press that output button.**
![MatrixMixer_Annotated1_3.png](MatrixMixer_Annotated1_3.png)
The Matrix Mixer (1/4" outputs selected)
**Tip:** Matrix Mixer controls can also be controlled remotely via MIDI CC messages. See [**MIDI**](https://manuals.line6.com/en/helix-stadium/VERSION/midi.md).
![Item 01](01.png) **Matrix Mixer Layer:** The current Matrix layer is indicated at the top of the screen (1/4" Outputs, XLR Outputs, Phones Output, or multiple outputs when two or more are linked).
![Item 2](02.png) **Global EQ Shortcut:** Tap to open the Global EQ for the selected Matrix layer. Each Matrix output (1/4", XLR, and Phones) gets its own Global EQ, regardless of whether any of them are linked. See [**Global EQ**](https://manuals.line6.com/en/helix-stadium/VERSION/global-eq.md) for details.
**For All Matrix Mixer Channel Strips:**
Adjusting the Matrix Mixer's controls determines the mix heard from the selected output (1/4", XLR, Phones, or linked outputs).
* Tap and drag a channel strip's vertical**Fader** ![Channel strip fader handle](FaderHandle.png) , or turn Knob 1\~8 beneath the respective fader to adjust its level. Press the Knob 1\~8 to reset the fader to 0.0 dB. The fader's current setting value is shown in white at the top of each channel.
* A multi-color level meter is displayed on each channel for reference.
* Tap a channel's **Pan slider** ![Channel strip Pan slider](PanSlider.png) to open the Pan panel and drag to adjust its Left/Right stereo balance. Tap the **Reset** button within the Pan panel to reset it back to Center.
* Tap the **Mute button** ![Mute button](MuteButton.png) to mute the channel. Tap again to un-mute the channel.
* Tap the **Solo button** ![Solo button](SoloButton.png) to mute all other non-solo-enabled channels. Tap again to un-solo the channel. (Note that the currently lit Output button flashes when any channels are solo-enabled, serving as an indicator when you're in other screens.)
* Tap the Solo buttons of multiple channels to add them to the solo bus.
* Tap-hold any enabled Solo button to clear all solos.
<!-- -->
* Tap and hold on the "Matrix" title at the top of the screen, and a prompt will appear alerting you that things could get loud (since some of your channel levels might currently be set significantly lower than the default 0.0 dB). Note that by default, the main output volume (the large Volume knob) is not reset---you can check the "**Reset output volume?**" box to reset it to 0.0 dB as well.
![MatrixResetAlert.png](MatrixResetAlert.png)
Matrix Mixer prompt/alert
* Tap **Reset** and all the current Matrix Mixer's controls to their initial defaults (Level to 0.0 dB, Pan to Center, and Mute and Solo to off).
![Item 3](03.png) **Home Channel:** Use this channel's controls to adjust the combined signal of all four Home \> Edit paths.
![Item 4](04.png) **Home Paths Show/Hide:** Tap the ![The expand button](ExpandButton.png) button to expand the Home channel to show its four individual path channels (1A, 1B, 2A, and 2B). Use these channels to meter and adjust each path independently. Tap the ![The hide button](Hidebutton.png) button to hide the individual path channels.
![Matrix_HomeExpanded.png](Matrix_HomeExpanded.png)
The Matrix Mixer with the Home channel expanded
![Item 5](05.png) **Song Channel:** Use to adjust the combined signal of all eight Song tracks.
![Item 6](06.png) **Song Tracks Show/Hide:** Tap the ![The expand button](ExpandButton.png) button to expand the Song channel to show its eight stereo track channels. Use these channels to meter and adjust each track independently. Tap the ![The hide button](Hidebutton.png) button to hide the individual track channels.
* Swipe the screen left or right to access all channels when the Home Path or Song Track channels are displayed.
**Tip:** When a song is uploaded from the Helix Stadium application, its track names are automatically added for the labels at the bottom of each Song Track 1-8 channel, as shown below. Optionally, you can tap the label for any Song Track channel to edit the name. These names are saved individually with each song. Also see [**Song Settings**](https://manuals.line6.com/en/helix-stadium/VERSION/the-song-screen.md#song-settings).
![Song_Expanded.png](Song_Expanded.png)
The Matrix Mixer with Song Track channels expanded
![Item 7](07.png) **Click Channel:** Use to adjust the Metronome's Click signal.
![Item 8](08.png) **Count In Channel:** Reserved for future functionality.^\*^
![Item 9](09.png) **USB In 1/2 Channel:** Use to adjust the audio USB 1/2 monitor signal (for monitoring your DAW when Helix Stadium is operating as your computer's audio interface).
![Item 10](10.png) **Bluetooth Audio Channel:** Use to adjust the playback signal from a paired Bluetooth^®^ audio device, for jamming along with Apple Music, Spotify, YouTube, etc. The Bluetooth Audio channel is grayed out unless a Bluetooth audio device is currently paired. See [**Bluetooth Connectivity**](https://manuals.line6.com/en/helix-stadium/VERSION/wifi-bluetooth-and-ethernet-connectivity.md) for details.
![Item 11](11.png) **Aux Channel:** Use to adjust the signal from the rear panel Aux L/R input (Helix Stadium's **Return 1/2** or ![Helix Stadium XL devices only](Icon_XL.png) Helix Stadium XL's **Return 3/4** ) for receiving a monitor feed from the Front of House console or connecting a drum machine, mixer, etc. The Aux channel is grayed unless the [**Global Settings \> Ins/Outs \>**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#6c56362d-db33-4eb0-ac46-2d690ec2d73e)**Return Type** is set to **Return 3/4** ; to enable it, set Return Type to **Aux**.
### Linking Outputs
Man, what a pain to constantly switch back and forth between outputs just to change Volume or tweak a Matrix cue mix! If you'd prefer to keep things simple, you can link any two---or all three---outputs so that they share the same Matrix Mixer layer and Volume knob control.
1. **Press and hold two (or all three) output buttons for 2 seconds.** A dialog appears, asking which output's Matrix layer you want as the reference (see below).
2. **Choose the desired output reference and then tap Link Outputs.** To unlink outputs, press and hold the linked output buttons again.
![Stadium_LinkOutputs.png](Stadium_LinkOutputs.png)
Link Outputs dialog
**Note:** Global EQ remains independent per output, regardless of whether any outputs are linked.
