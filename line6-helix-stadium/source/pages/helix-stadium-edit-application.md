 Breadcrumbs
# [] The Helix Stadium Application
[[panel-content]]
** Important! This section covers the Helix Stadium application version 1.4.0 (and later).**
-
The Helix Stadium application, available for macOS and Windows® computers, can connect with the Helix Stadium device either via Wi-Fi or USB for remote editing.
-
A “**USB-Update**” application connection is also available specifically for updating Helix Stadium device firmware (see [**Device Firmware Updates**](/en/helix-stadium/live/device-firmware-updates-using-the-helix-stadium-ap)).
-
The Helix Stadium application is supported on Helix Stadium family devices with firmware version 1.1.0 (or later).
-
For optimal performance and preset compatibility, we highly recommend updating to the latest available firmware and software versions.** **
-
The minimum versions for preset compatibility between Helix Stadium devices and the Helix Stadium Native plugin are: device firmware v1.3.2, Helix Stadium application version 1.3.3, and Helix Stadium Native version 1.33.
In addition to creating, editing, and managing your Stadium presets and asset files, the Helix Stadium app is also an integral part of the Stadium Showcase® functionality, where you can build songs within the app by adding audio files and uploading songs to your Stadium device to add flags and markers, enabling real-time triggering of Stadium and external devices. **The Helix Stadium application and Helix Stadium device firmware v1.2.0 (or later) are required for Showcase functionality.** Once you've installed and connected the Helix Stadium application using the instructions on this page, please refer to the** **[**Creating Showcase Songs**](/en/helix-stadium/live/song-view#731167cc-d1da-4345-99b9-89e4bea38d90) section for details. <IMG e137f098_MainAppGUI-PurpleNurple.png 812x461 alt='MainAppGUI-PurpleNurple.png'> The Helix Stadium application
## [Get-The-Helix-Stadium-Application] Get The Helix Stadium Application
Download the latest, free Helix Stadium app installer for macOS or Windows from [**line6.com/software**](https://line6.com/software/), launch the app installer, and follow its on-screen instructions to complete the installation.
### [Minimum-System-Requirements] Minimum System Requirements
The Helix Stadium application can be used on macOS and Windows computers with the following minimum system requirements. Later Operating Systems and higher hardware specifications are recommended.
-
**Operating System:**
-
macOS v14, Sonoma, 64-bit (Intel® and Apple Silicon processor types are supported)
-
Windows® 11 64-bit
-
**CPU:** Dual-Core 2.0GHz processor
-
**Memory:** 8 GB
-
**Storage:** 8 GB (to allow for firmware updates via the app)
-
Wi-Fi or Ethernet for connectivity to Helix Stadium hardware
-
Line 6 Helix Stadium ASIO® and WinUSB drivers (Windows only—no driver installation necessary for macOS)
-
Note that these drivers are installed by default with the Helix Stadium application v1.2 and later on Windows. A stand-alone Helix Stadium ASIO/WinUSB driver installer is also available at [**line6.com/software**](https://line6.com/software/).
-
USB 2 or faster connectivity (for optional USB firmware updating of Helix Stadium hardware)
## [Connect-to-your-Stadium-Device] Connect to your Stadium Device
To use the Helix Stadium application, you have the option to connect to your Stadium device either via Wf-Fi or USB to “sync” its content for real-time preset loading, editing, and import/export of asset files. When Helix Stadium is not connected, the Helix Stadium app displays the **Disconnected** splash screen. <IMG 905a99cf_App%20Splash%20Screen%20Disconnected.png 579x328 alt='App Splash Screen Disconnected.png'> The “Disconnected” splash screen
The Device Connection button on the app toolbar also displays the current status, as either not connected <IMG f756d3cd_ConnectionOptions_NotConnected.png 146x36 alt='Connection Options button - Not Connected indicator'> or connected <IMG 5b66ee37_Stadium%20XL%20USB%20Connected%20indicator.png 164x41 alt='the Stadium XL Wi-Fi Connected indicator'> . Please see the following steps to configure your Helix Stadium app-to-device connection.
[[panel-content]]
### [Application-and-Firmware-Update-Notification] Application and Firmware Update Notification
Upon launch of the Helix Stadium application and your Line 6 account log in (via the app’s <IMG 428200f3_My%20Account%20Button.png 122x37 alt='The My Account Button'> button), the app will automatically check online for both the Helix Stadium application and firmware updates. If you new versions are available, an Update button appears at the top left of the app, to the right of the Connection Indicator <IMG 91a413d0_Update%20Button.png 238x37 alt='Update Button'> . We recommend clicking the Update button to read about and install the available update(s).** **
**If prompted to update ****both**** the application and firmware, please update the Helix Stadium application ****first****.**
#### [Updating-the-Helix-Stadium-Application] Updating the Helix Stadium Application
If prompted, click <IMG c0caa01f_OK%20Button.png 68x17 alt='The OK Button'> to initiate the Helix Stadium application update. Note that you do not need to connect the app to your Stadium device to perform the application update. In the **App/Device Update** screen, be sure to click the **App** tab to access the details for the available application version, then click <IMG 51a57588_Download%20Update%20Button.png 142x36 alt='The Download Update Button'> to proceed. Follow the instructions on the additional screens to complete the update. <IMG ae5e9580_App_Update.png 626x240 alt='App_Update.png'> The Helix Stadium application Update prompt and App/Device Update screen
#### [Updating-the-Helix-Device-Firmware] Updating the Helix Device Firmware
If a Firmware Update is available, it can be performed using the Helix Stadium application (version 1.4.0 or later) using the app’s “USB-Update” <IMG 1fe445f7_USB-Update%20Connect%20Option.png 261x32 alt='The USB-Update Connect Option'> option in the app’s Connect to Device dialog. (Optionally, firmware updates can also performed on your device itself via its Wi-Fi connection, without the Helix Stadium application.) Please refer to the following [**Device Firmware Update**](/en/helix-stadium/live/device-firmware-updates-using-the-helix-stadium-ap) page for update instructions.
### [Managing-the-App-To-Device-Connection] Managing the App-To-Device Connection
1.
By default, your Helix Stadium [**Global Settings > Preferences**](/en/helix-stadium/live/global-settings) **> Remote Access** is set to “**Allow**,” allowing connections from the Helix Stadium application via any computer. Optionally, you can set Remote Access to “Require PIN” with Wi-Fi and USB connections for added security using the following steps.
-
Go to [**Global Settings > Preferences**](/en/helix-stadium/live/global-settings) and set **Remote Access** to **Require PIN**.
-
Also in Preferences, tap on the **Set PIN** button above Knob 5, type in your desired 4-digit PIN code, and tap <IMG e166e913_Done%20button.png 110x35 alt='the Done button'> . <IMG 7d55045f_SetPIN_Device.png 297x398 alt='SetPIN_Device.png'> Setting a PIN
1.
**Connect Using Wi-Fi or USB**
-
**To Connect via Wi-Fi:** Enable your computer’s Internet connection, and ensure your Stadium device is connected to the same network via Wi-Fi (or Ethernet)—see the [**Wi-Fi & Ethernet Connections**](/en/helix-stadium/live/wifi-bluetooth-and-ethernet-connectivity).
-
**To Connect via USB: **Connect from the Helix Stadium device’s USB-C port to your computer’s USB port.
1.
Launch the Helix Stadium app, click the <IMG 428200f3_My%20Account%20Button.png 122x37 alt='The My Account Button'> button, and log in to your Line 6 account.
1.
Click the <IMG 76fabf95_Application%20Connect%20button.png 104x25 alt='the Application Connect button'> button to open the **Connect To Device** dialog.*
-
If desired, keep the **Auto-connect at Launch** switch **on** (in the right position) <IMG 4fb1a44f_Auto-connect%20Switch.png 103x21 alt='Auto-connect Switch.png'> , and the app will attempt to connect automatically for future launches.
-
If you prefer that the **Auto-connect** feature use an existing USB connection rather than a Wi-Fi connection, set the **Prefer USB** switch on (in the right position).
1.
Click the **Connect** button <IMG f0e768d2_Connect%20Button.png 92x32 alt='Connect Button.png'> at the right of the desired Wi-Fi or USB instance of your Helix Stadium device within the lower pane of the dialog, as shown below. <IMG dac0e3b8_Connect%20Dialog_ConnectingWifi.png 185x303 alt='Connect Dialog_ConnectingWifi.png'> Connecting to Helix Stadium via Wi-Fi
-
-
When a Helix Stadium device is connected via USB, you’ll see two USB-type entries in the “Available” pane, as shown above:
-
**Connect to the “(USB)” entry ** <IMG 5338c4b5_Connect%20dialog%20-%20USB.png 198x31 alt='Connect dialog - USB entry'> **to use the Helix Stadium app for all its preset editing and librarian features.**
-
**Connect to the “(USB-Update)” entry ** <IMG 1fe445f7_USB-Update%20Connect%20Option.png 261x32 alt='The USB-Update Connect Option'> ** ****only**** to perform a firmware update using the Helix Stadium app** (see [**Device Firmware Updates**](/en/helix-stadium/live/device-firmware-updates-using-the-helix-stadium-ap)).
-
If your Stadium device is not appearing in the “Available” pane, try clicking the **Refresh** button <IMG a60cec56_Connect%20Refresh%20Button.png 32x32 alt='The Connect to Device - Refresh Button'> at the top of the dialog.
-
If you configured your Stadium’s Remote Access for “**Require PIN**” in Step 1, enter your 4-digit PIN when prompted and tap <IMG 123be6b8_Confirm%20Button.png 93x32 alt='Confirm button.png'> , as shown below.
[[panel-content]]
*******Note:** Alternatively, on app launch, you can click the <IMG 91df5f6c_Auto-Connect%20button.png 104x24 alt='Auto-Connect button.png'> button to skip the Connect to Device dialog and establish the app-to-device connection automatically. If you’ve configured your Stadium device’s Remote Access for “**Require PIN**,” you’ll be prompted to enter the PIN.
**If you encounter problems connecting the Helix Stadium app via Wi-Fi to your device with these steps, please use the **[**Manual IP Address option**](/en/helix-stadium/live/helix-stadium-edit-application#manual-ip)** below.** <IMG fdc63ab6_Connect%20PIN%20Prompt.png 472x318 alt='Connect PIN Prompt.png'> Connecting to a Helix Stadium device using a security PIN
1.
Once connected, the app’s toolbar button indicates the connection: Wi-Fi <IMG 5b66ee37_Stadium%20XL%20USB%20Connected%20indicator.png 164x41 alt='The Stadium XL Wi-Fi Connected indicator'> or USB <IMG 37ef8670_Connected%20Icon%20USB.png 153x32 alt='The Stadium XL USB Connected indicator'> and the app automatically syncs with Stadium. You can now start using the Helix Stadium app for real-time remote editing and importing/exporting asset files.
#### [Connecting-Using-Helix-Stadium’s-Manual-IP-Address] Connecting Using Helix Stadium’s Manual IP Address
Some Wi-Fi router configurations may prevent the app from connecting to your Stadium device when using the preceding steps. If you encounter this issue, please use the following steps to manually enter your device’s IP address for connection. Click to expand... Steps for Manual IP Address configuration.
[[expand-body]]
1.
On your Stadium device, go to the **Main Menu > **[**Wi-Fi Settings**](/en/helix-stadium/live/wifi-bluetooth-and-ethernet-connectivity)** **dialog, and note the IP address displayed there. This IP number is specific to your Stadium device's network connection. <IMG d3d30bbb_WiFi_IP%20Adress.png 761x687 alt='WiFi_IP Adress.png'> Your Stadium’s IP address appears in the Wi-Fi settings
1.
Launch the Helix Stadium app and click the <IMG 76fabf95_Application%20Connect%20button.png 104x25 alt='the Application Connect button'> button to launch the **Connect To Device** dialog.
1.
Enter your IP address in the Manual IP Address field and click <IMG 63e05a3f_Add%20Button.png 107x53 alt='Add Button.png'> . When you see your IP Address appear as “Available,” click its <IMG f0e768d2_Connect%20Button.png 92x32 alt='Connect Button.png'> button. <IMG 01c4d350_Connect_IPAddress.png 859x598 alt='Connect_IPAddress.png'> Connecting manually using your IP address
1.
The Helix Stadium app should then connect to your Stadium device via Wi-Fi using the entered IP address.
1.
Note that the Auto-Connect feature is not supported for future connections using the Manual IP Address method. Repeat step 1 above, and your IP address should be remembered and appear in the Manual IP Address field, making it easy to complete step 2.
#### [To-Disconnect-the-Helix-Stadium-app-from-the-Device] To Disconnect the Helix Stadium app from the Device
In most cases, you can simply exit the application. However, if you want to disconnect your current Wi-Fi or USB connection, such as if you want to change to the other connection type, you can do so in the **Connect to Device** dialog.
1.
Click the connection indicator at the top left of the app window to launch the Connect to Device dialog.
1.
Hover your mouse to the right of the green “Connected” device item at the top of the dialog and click its **Disconnect** button, as shown below. <IMG db0d3c0e_Connect%20Dialog_Disconnecting.png 185x303 alt='Connect Dialog_Disconnecting.png'> Disconnecting from the device (Wi-Fi)
## [Main-Application-Window] Main Application Window <IMG 40f97358_MainAppWindow_Annotated.png 836x484 alt='MainAppWindow_Annotated.png'> The main application window
 <IMG 5c15d7e1_01.png 34x33 alt='Item 1'> **Device Connection Indicator & Options:** Indicates the current app-to-device connection, as shown below. Click the indicator to open the **Connect To Device **windows for connectivity options. <IMG 1ac5cd19_App%20Connection%20Status.png 819x73 alt='App Connection Status.png'> The Device Connection Indicator
 <IMG eff00b9e_02.png 34x33 alt='Item 2'> **View Selectors ** <IMG a701c520_Toolbar%20View%20Buttons.png 355x46 alt='The Toolbar view selectors.'> **:** Selects the main Views displayed in the app. Please see the individual sections on this page for overviews of each: [**Home**](/en/helix-stadium/live/helix-stadium-edit-application#app-home), [**Librarian**](/en/helix-stadium/live/librarian-view), [**Command Center**](/en/helix-stadium/live/helix-stadium-edit-application#app-command-center), and [**Global EQ**](/en/helix-stadium/live/helix-stadium-edit-application#app=global-eq) Views. For details about the **New Song** screen <IMG 23127625_Toolbar%20New%20Song%20Screen%20button.png 45x46 alt='Toolbar New Song Screen button.png'> , please refer to the **Songs View > **[**Creating a New Song in the Stadium App**](/en/helix-stadium/live/song-view#731167cc-d1da-4345-99b9-89e4bea38d90) section.
 <IMG 0f59b933_03.png 34x33 alt='Item 3'> My **Account and Help ** <IMG 71ab0e30_Account-Help%20buttons.png 160x31 alt='Account-Help buttons.png'> **: **The toolbar buttons at the right provide access to the following:
-
**My Account:** Click to Log In, Log Out, and Manage your Line 6 account. When signed in, your account name is shown with a green account icon.
-
**Help:** Click to access the About Helix Stadium & Legal Info for app version, copyright, and accreditation details. You’ll also find a link for Helix Stadium Online Support, which will direct you to this online Owner’s Manual.
 <IMG adbcca0c_04.png 34x33 alt='Item 4'> **Preset Librarian Panel: **A compact Preset Librarian is displayed on the left of the Home View for easy searching and loading of your presets. Click and drag the panel’s right vertical divider to resize its width as desired, or click <IMG 6800225e_Preset%20Panel%20Hide%20button.png 31x34 alt='Preset Panel Hide button.png'> to hide it.
## [The-Home-View] The Home View
This main application window displays the current preset’s signal flow, where you can create and edit your presets, much like within the Stadium device's Home - Edit View screen. To the left of the app’s Home View, you can also access the Preset List to select a Setlist and load a preset directly into the Home View, as well as several other preset functions. Click the Manage button <IMG dd1943a8_Manage%20Button.png 38x35 alt='Manage Button.png'> to open the [**Preset Librarian View**](/en/helix-stadium/live/librarian-view) for additional Setlist and Preset management functions.
 / <IMG e45261c5_MainAppGUI-StadiumRockRig.png 812x462 alt='MainAppGUI-StadiumRockRig.png'> The Helix Stadium application
### [Creating-New-Presets] Creating New Presets
Choose a Preset Template to begin building your own custom tone. Select the **Empty Preset** template to start from scratch, or choose one of the other provided templates for a specific signal routing or input configuration.
1.
From the Home View - Menu button <IMG df7de91f_Menu%20Button.png 41x38 alt='Menu Button.png'> , select **New Preset** and choose the desired Preset Template.
[[panel-content]]
**Tip:** You can also create your own custom Preset Templates. Please see [**Saving Your Presets**](/en/helix-stadium/live/helix-stadium-edit-application#72390ce1-6fc2-4428-b660-944005dd12eb) below. <IMG 77b706e2_Select%20New%20Template.png 898x509 alt='Select New Template.png'>
Select **New Preset** from the menu, choose the desired template, and click <IMG 4034022c_NewPresetTemplateButton.png 183x36 alt='NewPresetTemplateButton.png'> .
 / <IMG 7c301fe6_New%20Template%20Preset.png 480x335 alt='A new Template Preset is loaded'>
A new, unsaved preset is created within the User Presets folder from the selected template.
1.
Add and edit blocks as desired to build your preset, then be sure to [**save the preset**](/en/helix-stadium/live/helix-stadium-edit-application#72390ce1-6fc2-4428-b660-944005dd12eb) <IMG 14962e36_The%20Preset%20Save%20Button.png 27x30 alt='The Preset Save Button.png'> to retain it in your library.
[[panel-content]]
**Tip:** Use the [**Templates Librarian**](/en/helix-stadium/live/librarian-view#import-templates-favorites) to manage your Preset Templates.
### [Editing-Your-Tones] Editing Your Tones
The Helix Stadium app’s Home View screen is functionally very similar to your Stadium device's Home > Edit screen. You can perform the following tasks in the app and hear your edit results in real-time.
**Add blocks:** Click on an empty location on any path in the app’s Home View and select the desired model from the Model List at the bottom left of the screen.
[[panel-content]]
**Tip:** When the Amp category is selected in the Model Browser, when you scroll down the Guitar Amp or Bass Amp list from the top, the Agoura type amp models appear first. When in the List view, a line appears to indicate where the Agoura type amps end and the HX type amps begin, as shown below. <IMG 4130725a_Agoura%20Amps%20Indicator.png 453x233 alt='Agoura Amps Indicator.png'> Agoura/HX amps indicator
**Edit block settings:** Click on any block in the app’s path to access its parameters in the Inspector panel - Edit Panel at the bottom right of the screen for editing. Also, see the following **Using the Focus View** section for more editing options.
-
**Sliders or Knobs?** Over the years, our customers have been pretty evenly split on their opinions for slider versus knob controls for parameter editing. Rather than weighing in on that debate, we’ve provided both options so you can choose. Use the **Slider/Knob** **selector ** <IMG bc1a2a59_Slider-Knob%20Switch.png 69x32 alt='The Slider-Knob Selector'> to set your preferred Inspector edit panel mode. 🤓
-
**Hold SHIFT + turn the Mouse Wheel or Drag on a Trackpad: **When the mouse cursor is directly over a parameter slider, knob, or its numerical value, turning the mouse wheel/dragging on the trackpad adjusts its value.
-
When the mouse cursor is directly over the vertical scrollbar at the right of the Edit Panel, turning the mouse wheel/dragging on the trackpad scrolls the panel contents vertically.
(When the mouse wheel or trackpad are used **without** holding SHIFT, this scrolls the panel vertically, regardless the mouse pointer position within the Edit Panel.)
-
Hover your mouse cursor over any block in the signal flow to access the **Block Bypass** and **Clear Block** buttons that appear above it: <IMG e16ee9bf_Block%20Hover%20Buttons.png 58x64 alt='Block Hover Buttons'>
-
Within the app’s Inspector edit panel, right-click on an individual parameter slider/knob for additional functions, such as Reset, Controller Assignment, and more.
[[panel-content]]
**Tip: Quickly change an existing block between mono and stereo versions. **Say you have a mono Cosmos Echo with your settings all tweaked, but now want to change it to a stereo Cosmos Echo without losing your settings…
1.
Click on the Delay block in the signal flow to select it.
1.
Click the mono/stereo selector to the right of the Cosmos Delay model name in the Inspector <IMG 8b685eca_Cosmos%20Echo%20Inspector%20header.png 275x36 alt='Cosmos Echo Inspector header'> .
1.
Tap **Yes** when prompted to convert to stereo.
The stereo version of the model is now loaded with all your applicable parameter values retained! Note that…
-
Any existing Controller or Snapshot assignments are not retained when changing the model’s mono/stereo version.
-
You can do the same to change a stereo effect block to mono.
-
This option is not available for models that are only offered in mono or stereo, or for Legacy type models.
-
Click and drag any block left/right to change its position in a path. Drag a block down from a main path to create a split/parallel path, or drag a block to any other existing path to move it there.
-
Right-click on a block to access its **Action Panel** to create Bypass, Controller, MIDI, or Snapshot Control assignments, Copy, Paste, Clear, Add to Favorites, and more.
-
Remember to click the toolbar’s **Save** **button** <IMG c109fe06_Preset%20Save%20Button.png 29x29 alt='Preset Save Button.png'> to save your preset to your device’s library—see the next section.
#### [Using-the-Focus-View] Using the Focus View
For editing, you can optionally tap the <IMG ced5ec64_FocusButton.png 29x30 alt='Focus View button'> button within the Inspector to open their **Focus View** screen for visual editing of the current Amp, Cab, or Effect model.* Much like when using Stadium’s Focus View screen, you can drag the target cursor toward any corner of the screen and hear the current model’s settings morph in real time toward the pre-determined settings for each. The mid-screen setting represents the model’s initial default settings. Please also see [**Focus View**](/en/helix-stadium/live/the-focus-view) for details. <IMG 002ccd8d_App%20Focus%20View%20-%20Amp.png 492x161 alt='App Focus View - Amp.png'> The application’s Focus View (Matchstick 30 amp selected)
[[panel-content]]
*******Note**: In addition to the right sidebar controls and “Based On” model graphic and info, some model types offer different controls and functions in their [**Focus View**](/en/helix-stadium/live/the-focus-view):
-
**Cab** models offer a handy mic position controller; when a Cab IR is loaded, its frequency response plot is displayed.
-
**EQ** models display a parametric or graphic EQ interface.
-
**Dynamics > Compressor **models include a Gain Reduction meter.
-
**Clones** (Amp, Amp+Cab, Preamp, and Distortion clones) display the clone file’s metadata that you optionally entered during its creation. The metadata display is for reference only—the fields are not editable.
### [Saving-Your-Presets] Saving Your Presets
Once you’ve edited your preset to your liking, save the preset to retain it in your Stadium’s Preset Library. Please also see the [**Saving Presets**](/en/helix-stadium/live/saving-presets-preset-templates) page for additional preset and setlist details.
-
Click the Save button <IMG c109fe06_Preset%20Save%20Button.png 29x29 alt='Preset Save Button.png'> at the top of the Home View to open the **Save Preset** dialog. <IMG d49d18c1_Save%20Preset%20Dialog.png 646x581 alt='Save Preset Dialog.png'> The Save Preset dialog
-
To save your changes to the currently saved preset, click the Save button <IMG 97f0d050_Save%20Button.png 154x37 alt='Save Button.png'> .
-
To name the preset, type in your desired name in the field at the top of the dialog <IMG 1ddf5b8a_Preset%20Name%20Field.png 558x41 alt='Preset Name Field.png'> .
-
To save a unique copy of the preset into a different location, select the desired location in the preset list:
-
If the selected location is empty, click the **Save As New** button <IMG 9b782ad7_Save%20As%20New%20Buttton.png 183x58 alt='The Save As New Buttton'> to save a copy there.
-
If the selected location already includes a preset, click the **Overwrite** button <IMG 5a71c4c5_Overwrite%20button.png 154x36 alt='Overwrite button.png'> to replace the current preset.
-
Note that saving a preset into a Setlist location also automatically saves its original preset file within the User Presets list (since Setlists contain only “aliases” that reference their original User Presets).
-
To save the preset as a Preset Template, click the **Save Template** button <IMG ff73e782_Save%20Template%20button.png 228x58 alt='The Save Template button'> and name and save the Template in the Add Template pop-up dialog.
-
To exit the Save Preset dialog without saving, click the **Cancel** button <IMG 618a3fa2_Canel%20Save%20button.png 28x29 alt='Canel Save button.png'> at the top right of the dialog.
[[panel-content]]
**Note:** Factory Presets are read-only. Therefore, the Factory Presets folder or list is not selectable within the Preset Save dialog. However, you can use the above “Save as New” steps to save a unique, editable copy of any Factory Preset in the User Presets folder.
## [Configuring-Bypass-and-Controller-Assignments] Configuring Bypass and Controller Assignments
Within the Helix Stadium application, Bypass and Controller Assignment options are available via right-click Action menus, as described in the following sections. Please also refer to the Stadium device’s [**Bypass and Control Assignment**](/en/helix-stadium/live/bypass-and-controller-assign) page for additional details regarding assignment types and behaviors.
### [Creating-and-Editing-a-Block-Bypass-Assignment] Creating and Editing a Block Bypass Assignment
Right-click on the block for which you want to create or edit a Bypass assignment to open its Action menu. <IMG dbff317b_AssignToSwitch.png 212x205 alt="A block's Action Panel"> A block’s Action panel - Assign to Block
-
**To assign to a Switch, Pedal, or XY controller:** Choose **Assign to Switch**. In the **Controller Assign** dialog that appears, select the specific switch, pedal, or external controller to which you want to assign the block bypass. To remove an existing Bypass assignment, select “None.”
-
**To create a MIDI Bypass assignment for the block:** Select **Assign MIDI** from the block’s Action menu. In the** MIDI Assign** dialog that appears, choose the desired MIDI Command type and its additional Value or Note options. To remove an existing MIDI Bypass assignment, select “None.”
-
**To additionally configure the block so that its Bypass is stored and recalled via Snapshots:** By default, the Set the block Action menu’s **Snapshot Bypass** switch is enabled <IMG 94e5c949_SnapshotBypassSwitch.png 165x36 alt='Snapshot Bypass Switch - enabled'> . If you want the block’s bypass state to not be stored/recalled with snapshots, disable this switch.
### [Creating-and-Editing-a-Parameter-Controller-Assignment] Creating and Editing a Parameter Controller Assignment
Practically any parameter for any block can be assigned to a switch, pedal, XY Controller, external, or MIDI for remote control. Most assigned command parameters also allow control via Snapshots. These options are configured in the app’s Parameter Panel.
1.
Click the block you want to create or edit a Controller assignment for.
1.
Within the lower right Parameter Panel, right-click on the desired knob (or slider, if using the panel’s Slider View) to open its Action menu. <IMG c8670a8a_Assign%20Controller.png 358x252 alt='Assign Controller.png'> The parameter’s Action menu - Controller Assign options
-
**To assign to a Switch, Pedal, or XY controller:** Choose **Assign Controller**. In the **Controller Assign** dialog that appears, select the specific switch or controller to which you want to assign. To remove an existing parameter assignment, select “None."
-
**To create a MIDI Bypass assignment for the parameter:** Select **Bypass MIDI Control** from the block’s Action menu. In the** MIDI Assign** dialog that appears, choose the desired MIDI Command type and its additional Value or Note options. To remove an existing MIDI parameter control assignment, select “None.”
-
**To additionally configure the parameter so that its values are stored and recalled via Snapshots:** Set the parameter Action menu’s** Snapshot Control** switch to its right position to enable it <IMG 1cbb0ef7_ParameterSnapshotControl.png 176x33 alt='the Parameter Snapshot Control switch - enabled'> .
[[panel-content]]
**Tip:** You can custom-name the label and/or recolor the LED for any assigned Stomp footswitch within the Command Center window (see next section). Right-click on the desired Stomp A or B footswitch within the app’s Command Center - Stomp A or Stomp B tab and choose **Label/Color**.
## [The-Command-Center-View] The Command Center View
This view displays the Command Center window for editing the Command Center options for the current preset. All functions within this window are the same as editing within the Stadium device’s Command Center screen. Please refer to the [**Command Center**](/en/helix-stadium/live/command-center) page for details. <IMG 0aac783e_Command%20Center.png 824x486 alt='Command Center.png'> The Command Center View (Stadium XL)
Configuring a MIDI CC assignment on a pedal controller
[[panel-content]]
**Tip:** To custom-name the label and/or recolor the LED for any assigned Stomp footswitch, right-click on the desired Stomp A or B footswitch within the app’s Command Center - Stomp A or Stomp B tab and choose **Label/Color**.
[[panel-content]]
**Tip:** Note that the EXP 1/EXP 2 Pedal controller in the app’s Command Center includes the purple and turquoise buttons above it (Stadium XL <IMG e69c2aec_XL%20Only%20Icon.png 31x16 alt='XL Only Icon.png'> only). You can select the purple button and then select the EXP Pedal controller below it to assign a unique MIDI command for EXP 1. Select the turquoise button and select the EXP Pedal controller to assign a unique MIDI Command for EXP 2. (This EXP 1/EXP 2 switch is not available in the Stadium device’s Command Center screen.) <IMG 36e721ea_Exp1-Exp2%20buttons.png 72x144 alt="The app's EXP 1 - EXP 2 buttons">
### [Snapshot-Control] Snapshot Control
For Command Center parameters that support it, you can right-click on a parameter slider and toggle the Snapshot Control switch on/off. Enabling Snapshot Control stores its values with snapshots and sends them on snapshot recall. See the [**Command Center**](/en/helix-stadium/live/command-center) page for additional info. <IMG 558d8afa_Command%20Center%20Snapshot%20Ctrl.png 364x210 alt='Command Center Snapshot Ctrl.png'> The Snapshot Control switch
## [The-Global-EQ-View] The Global EQ View
This view displays the Global EQ, providing access to the three Global EQs—one for each [**Matrix Mixer**](/en/helix-stadium/live/matrix-mixer) 1/4”, XLR, and Phones layer. All functions are the same as editing within the Stadium Device’s Global EQ screen. Please refer to the [**Global EQ**](/en/helix-stadium/live/global-eq) page for details. <IMG 5f02a54b_Global%20EQ.png 827x556 alt='Global EQ.png'> The Global EQ
 /
