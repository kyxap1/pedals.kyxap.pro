 Breadcrumbs
# [] USB Audio
Helix Stadium is a USB, multi-input/output, 24-bit, audio interface for macOS and Windows® computers and mobile devices, compatible with all major DAW software.*
[[panel-content]]
## [*For-USB-Audio-Operation] *For USB Audio Operation
-
USB audio functionality is available via Helix Stadium’s USB-C® port only.
-
For Windows® computers, it is recommended to install the [**Line 6 Helix Stadium ASIO****®**** driver**](https://line6.com/software/) for low-latency, 8-in/out functionality with DAW host applications (it is installed by default with the Helix Stadium application). Note that a restart of your computer will be required for the driver installation.
-
For macOS® computers, no driver installation is necessary.
-
For Apple or Android™ mobile devices, no driver installation is required.
-
For Apple iOS, iPadOS, and Android devices that do **not **include a USB-C connection, a USB adapter is required (sold separately):
-
For iOS and iPadOS devices, a USB-to-Lightning (Camera Kit) adapter is required.
-
For Android devices, a USB OTG (On-The-Go) adapter is required.
-
Please refer to Helix Stadium firmware Release Notes for driver support specific to the latest Windows and macOS operating systems.
## [Using-USB-Audio] Using USB Audio
With the Helix Stadium’s default Input and Output settings, you’ll automatically hear audio software playback on USB 1/2 routed directly to the Stadium XLR, 1/4", and Phones outputs. This lets you jam along with YouTube™, iTunes, or your DAW tracks without hearing them processed by the current preset’s amp and effect blocks.
[[panel-content]]
**Tip!** Alternatively, you can stream music playback from your mobile device or music player to Helix Stadium using Bluetooth—see the [**Bluetooth Connectivity**](/en/helix-stadium/live/wifi-bluetooth-and-ethernet-connectivity) section.
If you set your DAW software track to record from Stadium’s USB 1/2 output, you’ll capture your Stadium-processed signal in the DAW track—with zero-latency monitoring since your input signal is heard from the Stadium hardware outputs before it is routed through your software. The Helix Stadium signal path that is heard on USB Out 1/2 is also determined by the [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e) **USB Out 1-2** settings (Direct Out, or the [**Matrix Mixer**](/en/helix-stadium/live/matrix-mixer) for the 1/4”, XLR, or Phones outputs).
The additional Stadium USB audio inputs and outputs are available as selectable options for the Input and Output blocks, as well as within your DAW software’s track menus. You can utilize these USB ins and outs for numerous routing configurations, all without patching extra cables—see the following recording and Re-amping section examples.
### [ASIO-Driver-Settings-(Windows)] **ASIO Driver Settings (Windows)**
When using Stadium as an audio interface with Windows DAW applications, it is highly recommended to configure the software to use the **Line 6 Helix Stadium ASIO driver **(installed by default when installing the Helix Stadium application, or available as a free downloadable installer from [**line6.com/software**](http://line6.com/software))**.** The Line 6 ASIO driver delivers low-latency audio performance required for DAW recording on Windows systems, operating at sample rates of 44.1kHz, 48kHz, 88kHz, or 96kHz with ASIO - Windows audio applications. Driver selection is typically found in your DAW software’s Preferences or Options dialog—see your software’s documentation.
Once you’ve selected Helix Stadium as the ASIO device within your DAW software’s audio device settings, you’ll also see a button in its settings for “ASIO Control Panel” (or with a similar title). Press this button to launch the Line 6 Driver Control panel. <IMG 3095c32b_Setting%20ASIO%20Buffer_1-2.png 822x145 alt='Setting ASIO Buffer_1-2.png'> Opening the ASIO Line 6 Driver Control Panel from a DAW host (Steinberg Cubase®)
-
**ASIO Buffer Size:** The goal is to set the optimal Buffer Size to achieve the lowest possible latency in your DAW software while maintaining glitch-free audio performance. Smaller buffer sizes result in lower latency; however, they also increase the processing demands on your computer, which can cause clicks, pops, or other audio artifacts. From the panel’s **ASIO Buffer Size** menu, choose a lower value to try first, and click **Apply**. If you encounter audio performance issues in your DAW, return to this panel and select a slightly higher value; this typically resolves the problem. Please also refer to your DAW host application’s documentation for more information about its own specific audio device, buffer, and project settings. Close the Line 6 Driver Control panel to return to working in your DAW application.
[[panel-content]]
**Note:** Windows multimedia applications, such as Windows Media Player, iTunes, and web browser apps, use the included WDM driver for playback and recording. You can optionally set Helix Stadium as your “default” USB audio interface for these multimedia applications using the Windows Sound control panel options (Windows Settings > System > Sound). These Windows Sound settings are completely independent of your DAW host application’s ASIO driver selection and settings for Helix Stadium.
### [Core-Audio-Driver-Settings-(macOS)] Core Audio Driver Settings (macOS)
No additional drivers are required to use Helix Stadium as an audio interface for macOS applications. Helix Stadium automatically uses the Mac computer's Core Audio USB driver when you connect to its USB port, offering low-latency, 48kHz native sample rate, 24-bit operation. Helix Stadium will appear as a selectable Core Audio device in the Mac **Utilities** > **Audio MIDI Setup **panel and/or directly within your macOS DAW host and other multimedia applications. <IMG cc187fdb_LogicPro_AudioSettings.png 375x266 alt='LogicPro_AudioSettings.png'> Selecting Helix Stadium XL as the Core Audio device in Apple Logic Pro’s Audio Settings
### [Hardware-Monitoring-vs.-Software-Monitoring] Hardware Monitoring vs. Software Monitoring
Helix Stadium provides “hardware monitoring,” which allows you to hear your live input signal at all times, independent of your Digital Audio Workstation (DAW) software’s monitor settings. Hardware monitoring can be desirable since it allows you to hear your live guitar with processing added and essentially “latency-free” since the monitor signal is not routed through your DAW software.
In some DAW recording scenarios, it may be preferable to utilize your recording application’s “input monitoring” (or, sometimes called “software monitoring”) feature, which routes your live input signal through the software’s armed recording track, thus allowing you to monitor the input processed by any plugins you may have inserted on the track. However, one downside of DAW software monitoring is that your live input signal will be slightly delayed as it is routed through the software and back to Stadium’s outputs, which is referred to as “latency.” Helix Stadium devices are designed to provide low-latency operation. For additional information and settings, see the preceding **ASIO Driver Settings (Windows)** section.
When a DAW track’s software monitoring is active, you’ll likely not want to hear the Stadium hardware monitoring signal simultaneously. To achieve this, set the Stadium Output block to USB Out 3/4 or 5/6. These Output block options will route your Stadium-processed, stereo signal to your DAW software without providing the Stadium hardware monitoring to USB 1/2. Then set your DAW track to receive the signal from the same selected Stadium USB Out, allowing you to record the Stadium-processed signal into the track. Alternatively, you can set the DAW track input to Stadium USB 7 or USB 8 to record a dry DI signal—see the next section.
## [DI-Recording-and-Re-amping] DI Recording and Re-amping
A common DAW recording technique is to record a dry DI (Direct Input) signal, such as the unprocessed signal from your guitar, bass, or mic, along with your miced or processed tone. This allows you to process the DI track later with plugins and/or “Re-amplify” the DI track through an amp or other outboard gear. Helix Stadium has handy options built right in for recording DI tracks and for easy “Re-amping” of DI tracks back through your own Stadium tones, all without extra hardware or cabling!
Helix Stadium offers two special DI outputs, USB Outs 7 and 8, which appear as available options within your DAW software track input menus. These two dedicated USB Outs are tapped directly from your choice of Helix Stadium input sources. To configure the Stadium input source for each, go to [**Global Settings > Ins/Outs >**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e)** Re-amp Src (USB 7)** and **Re-amp Src (USB 8)**, where you can select your preferred Instrument, Mic, or other source for each. <IMG 749f4cdf_In_OutGlobalRe-AmpSettings.png 640x105 alt='In_OutGlobalRe-AmpSettings.png'> The Re-amp Source Global Settings for USB 7 and USB 8 Outputs
### [Recording-a-Dry-DI-Track] Recording a Dry DI Track
For this example, we’ll record guitar into two DAW tracks simultaneously, with one capturing the unprocessed DI guitar and the other the Helix Stadium-processed tone.
 <IMG 5e421096_01.png 34x33 alt='Item 01'> In the Stadium’s [**Global Settings > Ins/Outs**](/en/helix-stadium/live/global-settings#6c56362d-db33-4eb0-ac46-2d690ec2d73e), set **Re-amp Src Out USB 7** to **Instrument 1** (on Helix Stadium XL) or **Instrument** (on Helix Stadium).
 <IMG 2a8af831_02.png 34x33 alt='Item 2'> Dial in your desired Helix Stadium Amp & Effects while keeping the Stadium Input and Output blocks both set to the default settings.
 <IMG eef62a58_03.png 34x33 alt='Item 3'> Create two new audio tracks in your DAW software project:
-
Create one mono-input track to record the dry DI guitar, and set the track’s input to Stadium’s **USB 7**.
-
Create one stereo-input track to record your full, stereo Stadium-processed tone and set the track’s input to **USB 1/2**. <IMG 31d2c724_DIRecording_WhiteOnBlack.jpg 1838x946 alt='DIRecording_WhiteOnBlack.jpg'> Recording DI & processed tracks simultaneously through Helix Stadium
 <IMG e85a06aa_04.png 34x33 alt='Item 4'> Set both tracks’ outputs, as well as the DAW Master output, to Stadium’s USB 1/2 to allow all tracks to play back through Stadium.
[[panel-content]]
**Note:** Setting the stereo track’s output to Stadium’s USB Out 1/2 allows you to hear your Stadium-processed tone via the Stadium hardware monitoring while recording. For this configuration, disable software monitoring on all DAW tracks.
 <IMG 2d609a99_05.png 34x33 alt='Item 5'> Arm both these DAW audio tracks, hit the Record button, and start laying down your guitar performance.
Now, you have your Stadium-processed track to mix with the project, and a separate DI track to experiment with further using DAW plugins and/or Re-amping (see the next section).
### [Re-amping-Through-Helix-Stadium] Re-amping Through Helix Stadium
If your DAW software offers options for routing individual audio tracks to outputs other than the main Stadium USB Out 1/2, you can use these steps to Re-amp a dry recorded DI track.
 <IMG 5e421096_01.png 34x33 alt='Item 01'> In your DAW software, set the DI track’s Output setting to a Stadium stereo USB Out other than USB Out 1/2. For this example, we’ll use Stadium’s USB Out 3/4.
 <IMG 2a8af831_02.png 34x33 alt='Item 2'> Create a new stereo track in your DAW project and set its Input and Output to USB 1/2. Let’s name this track “Re-amped.” Arm the track for recording. Disarm recording on all other tracks.
[[panel-content]]
**Note:** In some DAW software, activating the software monitoring feature on this “Re-amped” track may also be necessary to monitor the Stadium-processed signal when playing back your project. See your software’s documentation.
 <IMG eef62a58_03.png 34x33 alt='Item 3'> On Stadium, select the Input block and set it to receive from the same USB stereo pair (USB In 3/4) and keep the Output block set to the default (Matrix 1/4”, XLR, Phones) combo output. Load your choice of Amp and Effects on the current Stadium preset. <IMG 2660db47_Stadium_Reamp_WhiteOnBlack.jpg 1619x894 alt='Stadium_Reamp_WhiteOnBlack.jpg'> Re-amping a DI track through Helix Stadium
 <IMG e85a06aa_04.png 34x33 alt='Item 4'> Now play your DAW project, and you’ll hear the DI track “Re-amped” through Stadium. Adjust the DI track’s volume slider to make sure the signal feeding into Stadium is not too hot. Tweak your preset’s amp & effects as desired while listening to your project mix.
 <IMG 2d609a99_05.png 34x33 alt='Item 5'> Once you have your Re-amplified guitar tone sounding the way you like it, solo both the DI and Re-amped tracks, return to the start of the project, and hit the DAW Record button, allowing it to capture the signal into the new Re-amped track in real-time.
Allow the DI track to play to the end, stop recording, and you’ve created your new Re-amped guitar track!
[[panel-content]]
**Tip:** Note that you still have your original Guitar DI recording. You can repeat this process to create additional Re-amped tracks with different Stadium Amps & Effects, add plugins, blend with your original guitar track, and more.
