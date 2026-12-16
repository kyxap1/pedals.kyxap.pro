# The Helix Stadium Application
![Helix Stadium App - Home View.png](Helix Stadium App - Home View.png)
The Helix Stadium application
**Important! This section covers the Helix Stadium application version 1.5.0 (and later).**
* The Helix Stadium application, available for macOS and Windows^®^ computers, can connect with the Helix Stadium device either via Wi-Fi or USB for remote editing. A "USB-Update" application connection is available specifically for updating Helix Stadium device firmware (see[**Device Firmware Updates**](https://manuals.line6.com/en/helix-stadium/VERSION/device-firmware-updates-using-the-helix-stadium-ap.md)**).**
* For optimal performance and preset compatibility, we highly recommend updating to the latest available firmware and software versions from[**line6.com/software**](https://line6.com/software/), launching the app installer, and following its on-screen instructions to complete the installation.
* The Helix Stadium application is supported on Helix Stadium family devices with firmware version 1.1.0 (or later).
* The *minimum* versions for preset compatibility between Helix Stadium devices and the Helix Stadium Native plugin are device firmware v1.3.2, Helix Stadium application version 1.3.3, and Helix Stadium Native version 1.33.
**In addition to creating, editing, and managing your Stadium presets and asset files, the free Helix Stadium Application also includes:**
**Integrated Green Room Access:**
Green Room is the Line 6 online community for musicians, offering Presets, IRs, Clones, and more for Helix Stadium. The Helix Stadium app provides an integrated Green Room View, providing the ability to instantly audition and load presets and other assets directly to your Stadium device. Please see the [**Green Room View**](https://ygg-manuals.atlassian.net/wiki/spaces/GREENROOM/overview) section. Version 1.5 (or later) Stadium firmware and app are required.
**Showcase Song Creation and Song Management:**
As an integral part of the Stadium Showcase^®^ functionality, the Helix Stadium app lets you build songs by adding audio files and uploading them to your Stadium device to add flags and markers, enabling real-time triggering of Stadium and external devices. You can also add a full stereo mix audio file and split it into stems. The Helix Stadium application and Helix Stadium device firmware v1.2.0 (or later) and a microSD card are required for Showcase functionality. Please see the[**Creating Showcase Songs**](https://manuals.line6.com/en/helix-stadium/VERSION/song-view.md)section.
## **Get The Helix Stadium Application**
Download the latest free Helix Stadium app installer for macOS or Windows from [line6.com/software](http://line6.com/software), launch the installer, and follow the on-screen instructions to complete the installation.
### Minimum System Requirements
The Helix Stadium application can be used on macOS and Windows computers with the following *minimum* system requirements. Later operating systems and specifications are recommended.
* Operating System:
* macOS v14, Sonoma, 64-bit (Intel^®^ and Apple Silicon processor types are supported)
* Windows^®^ 11, 64-bit
* CPU: Dual-Core 2.0GHz processor
* Memory: 8 GB
* Storage: 8 GB (to allow for firmware updates via the app)
* Wi-Fi or Ethernet for connectivity to Helix Stadium hardware (alternatively, USB connectivity to hardware for editing features is available) and for the [**Green Room View's**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#green-room) online features
* Line 6 Helix Stadium ASIO^®^ and WinUSB drivers (Windows only---no driver installation necessary for macOS)
* Note that these drivers are installed by default with the Helix Stadium application on Windows. A stand-alone Helix Stadium ASIO/WinUSB driver installer is also available at [**line6.com/software**](https://line6.com/software/)
* USB 2 or faster connectivity (for USB audio/MIDI and optional USB connection to Helix Stadium hardware firmware and device firmware updates)
## Connect to your Stadium Device
To use the Helix Stadium application, connect to your Stadium device via Wi-Fi or USB to "sync" its content for real-time preset loading, editing, and asset file import/export. When Helix Stadium is not connected, the Helix Stadium app displays the Disconnected splash screen.
![App Splash Screen Disconnected.png](App Splash Screen Disconnected.png)
**The "Disconnected" splash screen**
The Device Connection button on the app toolbar also displays the current status, as either not connected ![Connection Options button - Not Connected indicator](ConnectionOptions_NotConnected.png) or connected ![the Stadium XL Wi-Fi Connected indicator](Stadium XL USB Connected indicator.png) . Please see the following steps to configure your Helix Stadium app-to-device connection.
### Application and Firmware Update Notification
Upon launch of the Helix Stadium application and your Line 6 account log in (via the app's ![The My Account Button](My Account Button.png) button), the app will automatically check online for both the Helix Stadium application and firmware updates. If newer versions are available, an Update button appears at the top left of the app, to the right of the Connection indicator ![Update Button](Update Button.png) . We recommend clicking the **Update** button to read about and install the available update(s).
If prompted to update *both* the application and firmware, please update the Helix Stadium application ***first***.
#### Updating the Helix Stadium Application
If prompted, click ![The OK Button](OK Button.png) to initiate the Helix Stadium application update. Note that you do not need to connect the app to your Stadium device to perform the application update. In the App/Device Update screen, be sure to click the App tab to access the details for the available application version, then click ![The Download Update Button](Download Update Button.png) to proceed. Follow the instructions on the additional screens to complete the update.
![App_Update.png](App_Update.png)
The Helix Stadium application Update prompt and App/Device Update screen
#### Updating the Helix Device Firmware
If a Firmware Update is available, it can be performed using the Helix Stadium application (version 1.4.0 or later) using the app's "USB-Update" ![The USB-Update Connect Option](USB-Update Connect Option.png) option in the app's Connect to Device dialog. (Optionally, you can also update the firmware on your device via its Wi-Fi connection, without the Helix Stadium application.) Please refer to the following [**Device Firmware Update**](https://manuals.line6.com/en/helix-stadium/VERSION/device-firmware-updates-using-the-helix-stadium-ap.md) page for update instructions.
### Managing the App-To-Device Connection
1. By default, your Helix Stadium [**Global Settings \> Preferences**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md)**\> Remote Access** is set to "Allow," allowing connections from the Helix Stadium application via any computer. Optionally, you can set Remote Access to "Require PIN" with Wi-Fi and USB connections for added security using the following steps.
* Go to [**Global Settings \> Preferences**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md) and set Remote Access to Require PIN.
* Also in Preferences, tap on the Set PIN button above Knob 5, type in your desired 4-digit PIN code, and tap ![the Done button](Done button.png) .
![SetPIN_Device.png](SetPIN_Device.png)
Setting a PIN
2. Connect Using Wi-Fi or USB.
* To Connect via Wi-Fi: Enable your computer's Internet connection, and ensure your Stadium device is connected to the same network via Wi-Fi (or Ethernet)---see the [**Wi-Fi \& Ethernet Connections**](https://manuals.line6.com/en/helix-stadium/VERSION/wifi-bluetooth-and-ethernet-connectivity.md).
* To Connect via USB: Connect from the Helix Stadium device's USB-C port to your computer's USB port.
3. Launch the Helix Stadium app, click the ![The My Account Button](My Account Button.png) button, and log in to your Line 6 account.
4. Click the ![the Application Connect button](Application Connect button.png) button to open the Connect To Device dialog.\*
* If desired, keep the Auto-connect at Launch switch on (in the right position) ![Auto-connect Switch.png](Auto-connect Switch.png) , and the app will attempt to connect automatically for future launches.
* If you prefer that the Auto-connect feature use an existing USB connection rather than a Wi-Fi connection, set the Prefer USB switch on (in the right position).
5. Click the Connect button ![Connect Button.png](Connect Button.png) at the right of the desired Wi-Fi or USB instance of your Helix Stadium device within the lower pane of the dialog, as shown below.
![Connect Dialog_ConnectingWifi.png](Connect Dialog_ConnectingWifi.png)
**Connecting to Helix Stadium via Wi-Fi**
*
* When a Helix Stadium device is connected via USB, you'll see two USB-type entries in the "Available" pane, as shown above:
* Connect to the "(USB)" entry ![The USB connection option](/__attachments/a_63515fc2fb1d962835a61ce2972e184865010fefc4341de0869010154a7a6391/Connect%20dialog%20-%20USB.png?cb=98a324a097b2b4551e1d7e08dbb1b136) to use the Helix Stadium app for all its preset editing and librarian features.
* Connect to the "(USB-Update)" entry ![The USB-Update Connect Option](/__attachments/a_28b8a6f21e5b4aaa1d5f35a1b7d310793164936151226bc1b15edbe7fee5e1d0/USB-Update%20Connect%20Option.png?cb=47d4429325946a5d298ee7bf066c59a8) ***only*** to perform a firmware update using the Helix Stadium app (see[**Device Firmware Updates**](/en/helix-stadium/VERSION/device-firmware-updates-using-the-helix-stadium-ap.md)).
* If your Stadium device is not appearing in the Available pane, try clicking the Refresh button ![The Connect to Device - Refresh Button](Connect Refresh Button.png) at the top of the dialog.
* If you configured your Stadium's Remote Access for "Require PIN" in Step 1, enter your 4-digit PIN when prompted and tap ![Confirm button.png](Confirm Button.png) , as shown below.
^**\***^**Note:** Alternatively, on app launch, you can click the ![Auto-Connect button.png](Auto-Connect button.png) button to skip the Connect to Device dialog and establish the app-to-device connection automatically. If you've configured your Stadium device's Remote Access for "Require PIN," you'll be prompted to enter the PIN.
If you encounter problems connecting the Helix Stadium app via Wi-Fi to your device with these steps, please use the [**Manual IP Address option**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#manual-ip) below.
![Connect PIN Prompt.png](Connect PIN Prompt.png)
**Connecting to a Helix Stadium device using a security PIN**
5. Once connected, the app's toolbar button indicates the connection: Wi-Fi ![The Stadium XL Wi-Fi Connected indicator](Stadium XL USB Connected indicator.png) or USB ![The Stadium XL USB Connected indicator](Connected Icon USB.png) and the app automatically syncs with Stadium. You can now start using the Helix Stadium app for real-time remote editing and importing/exporting asset files.
#### Connecting Using Helix Stadium's Manual IP Address
Some Wi-Fi router configurations may prevent the app from connecting to your Stadium device when using the preceding steps. If you encounter this issue, please use the following connection steps to manually enter your device's IP address.
Click to expand... Steps for Manual IP Address configuration.
1. On your Stadium device, go to the Main Menu \> [Wi-Fi Settings](https://manuals.line6.com/en/helix-stadium/VERSION/wifi-bluetooth-and-ethernet-connectivity.md) dialog, and note the IP address displayed there. This IP number is specific to your Stadium device's network connection.
![WiFi_IP Adress.png](WiFi_IP Adress.png)
Your Stadium's IP address appears in the Wi-Fi settings
2. Launch the Helix Stadium app and click the ![the Application Connect button](Application Connect button.png) button to launch the Connect To Device dialog.
3. Enter your IP address in the Manual IP Address field and click ![Add Button.png](Add Button.png) . When you see your IP Address appear as "Available," click its ![Connect Button.png](Connect Button.png) button.
![Connect_IPAddress.png](Connect_IPAddress.png)
Connecting manually using your IP address
4. The Helix Stadium app should then connect to your Stadium device via Wi-Fi using the entered IP address.
5. Note that the Auto-Connect feature is not supported for future connections using the Manual IP Address method. Repeat step 1 above, and your IP address should be remembered and appear in the Manual IP Address field, making it easy to complete step 2.
#### To Disconnect the Helix Stadium app from the Device
In most cases, you can simply exit the application. However, if you want to disconnect your current Wi-Fi or USB connection, such as if you want to change to the other connection type, you can do so in the Connect to Device dialog.
1. Click the connection indicator at the top left of the app window to launch the Connect to Device dialog.
2. Hover your mouse to the right of the green "Connected" device item at the top of the dialog and click its Disconnect button, as shown below.
![Connect Dialog_Disconnecting.png](Connect Dialog_Disconnecting.png)
**Disconnecting from the device (Wi-Fi)**
## **Main Application Window**
![MainAppWindow_Annotated.png](MainAppWindow_Annotated.png)
The main application window
**Tip:** Handy tooltips, block type/model names, and parameter descriptions pop-up automatically when you hover your mouse cursor over controls, blocks, and parameters within the main app window, as shown below. You can disable these items in the Settings window if desired. Also see the [**About/Help/Settings**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#settings) button details below.
![Tooltips.gif](Tooltips.gif)
Pop-up tooltips, block names, and parameter descriptions are shown
![Item 1](01.png) **Device Connection Indicator \& Options:**Indicates the current app-to-device connection, as shown below. Click the indicator to open the Connect To Device windows for connectivity options.
![App Connection Status.png](App Connection Status.png)
**The Device Connection Indicator**
![Item 2](02.png) **View Selectors** ![All View Buttons.png](All View Buttons.png) **:**Selects the main Views displayed in the app.
**Select the View displayed in the app.**
*
* ![Home button selected.png](Home button selected.png) **Home View:** Load, create, and edit presets. See the following [**Home View**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#app-home)section for descriptions of numerous editing features.
* ![Librarian button selected.png](Librarian button selected.png) **Librarian:** Import, export, and manage your Stadium preset and asset files. See the[**Librarian**](https://manuals.line6.com/en/helix-stadium/VERSION/librarian-view.md)page.
* ![Command Center button selected.png](Command Center button selected.png) **Command Center:** Configure the Stadium device's pedals and switches to send MIDI and other controller commands. See the following[**Command Center**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#app-command-center)section.
* ![Global EQ button selected.png](Global EQ button selected.png) **Global EQ:** Configure the Stadium device's Global EQ. See the following [**Global EQ**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#app=global-eq)section.
* ![Green Room button selected.png](Green Room button selected.png) **Green Room:** Enter the Line 6 [**Green Room**](#)online community directly in the app, where you can discover Stadium tones and other assets, chat with other users, watch tutorials, and much more!
* ![New Song Window](New Song Window.png) **New Song Window:** Create Showcase songs by adding audio files and transferring them to your Stadium device. See the Songs View \> [**Creating a New Song in the Stadium App**](https://manuals.line6.com/en/helix-stadium/VERSION/song-view.md)section.
![Item 3](03.png) **Account, Help, Settings, and Controller Panel Controls**
**My Account and Help** ![Account-Help buttons.png](Account-Help buttons.png) **: The toolbar buttons at the right provide access to the following options.**
* **My Account:**Click to Log In, Log Out, and Manage your Line 6 account options. When signed in, your account name is shown with a green account icon
![Account Button Mennu.png](Account Button Mennu.png)
My Account menu
* **Log In/Log Out:**Click to log in to your Line 6 account. Being logged in is necessary for receiving update alerts, performing updates, and
* **About/Help/Settings:**Click to access the following items:
![Help Menu Expanded.png](Help Menu Expanded.png)
**About/Help/Settings menu**
*
* **About: Opens the About window, which includes details about the Helix Stadium app version, copyrights, legal info, and accreditations.**
* **Help: Opens this online Owner's Manual you are now reading in your browser app.**
* **Settings: Opens the Settings window where you can choose to show or hide the app's Tooltips and block Parameter descriptions, as shown below. By default, all are enabled to appear when hovering your mouse over controls and blocks in the app's main window.**
![App Settings window.png](App Settings window.png)
**The App Settings window**
**Controller Assignment Panel Button** ![Automation button.png](Automation button.png)
Click to change out the lower Edit Panel section of app window to show the Controller Assignment Panel, where hardware, snapshot, and MIDI controller assignments for the curent preset can be created, viewed, and edited. See the following [**Controller Assignment Panel**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#app-controller-panel) section for details.
![Item 4](04.png) **Preset Librarian Panel:** A compact Preset Librarian is displayed on the left of the Home View for easy searching and loading of your presets. Click and drag the panel's right vertical divider to resize its width as desired, or click ![Preset Panel Hide button.png](Preset Panel Hide button.png) to hide it.
### Customizing the App Window
You can resize the Helix Stadium app's main window and its panels as preferred to best fit your screen and workflow, as shown in the video below.
![Resizing the App Window.gif](Resizing the App Window.gif)
Resizing and showing/hiding panels in the app
## The Home View
This main application window displays the current preset's signal flow, where you can create and edit presets, much like within the Stadium device's Home - Edit View screen. To the left of the app's Home View, you can also access the Preset List to select a Setlist and load a preset directly into the Home View, as well as several other preset functions. Click the Manage button ![Manage Button.png](Manage Button.png) to open the [**Preset Librarian View**](https://manuals.line6.com/en/helix-stadium/VERSION/librarian-view.md) for additional Setlist and Preset management functions.
![Helix Stadium App - Home View.png](Helix Stadium App - Home View.png)
The Home View screen - an Amp block is selected, showing its parameters
### Creating New Presets
Choose a Preset Template to begin building your own custom tone. Select the **Empty Preset** template to start from scratch, or choose one of the other provided templates for a specific signal routing or input configuration.
1. From the Home View - Menu button ![Menu Button.png](Menu Button.png) , select **New Preset** and choose the desired Preset Template.
**Tip:** You can also create your own custom Preset Templates. Please see [**Saving Your Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#72390ce1-6fc2-4428-b660-944005dd12eb) below.
![Selecting a New Preset Template](Select New Template.png)
Select **New Preset** from the menu, choose the desired template, and click ![NewPresetTemplateButton.png](NewPresetTemplateButton.png) .
![New Template Preset.png](New Template Preset.png)
A new, unsaved preset is created within the User Presets folder from the selected template.
2. Add and edit blocks as desired to build your preset, then be sure to [**save the preset**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md#72390ce1-6fc2-4428-b660-944005dd12eb) ![The Preset Save Button.png](The Preset Save Button.png) to retain it in your library.
**Tip:** Use the [**Templates Librarian**](https://manuals.line6.com/en/helix-stadium/VERSION/librarian-view.md) to manage your Preset Templates.
### Editing Your Tones
The Helix Stadium app's Home View screen is functionally very similar to your Stadium device's Home \> Edit screen. You can perform the following tasks in the app and hear your edit results in real-time.
**Add blocks:** Click on an empty location on any path in the app's Home View and select the desired model from the Model List at the bottom left of the screen.
**Tip:** When the Amp category is selected in the Model Browser, when you scroll down the Guitar Amp or Bass Amp list from the top, the Agoura type amp models appear first. When in the List view, a line appears to indicate where the Agoura type amps end and the HX type amps begin, as shown below.
![Agoura Amps Indicator.png](Agoura Amps Indicator.png)
Agoura/HX amps indicator
**Edit block settings:** Click on any block in the app's path to access its parameters in the Inspector panel - Edit Panel at the bottom right of the screen for editing. Also, see the following **Using the Focus View** section for more editing options.
* **Sliders or Knobs?** Over the years, our customers have been pretty evenly split on their opinions for slider versus knob controls for parameter editing. Rather than weighing in on that debate, we've provided both options so you can choose. Use the **Slider/Knob** **selector** ![The Slider-Knob Selector](Slider-Knob Switch.png) to set your preferred Inspector edit panel mode. 🤓 Note that mouse wheel and other gestures function slightly differently in the slider versus knob views---please expand the section below for details.
Click to Show Edit Panel Mouse \& Key Modifier Shortcuts...
### Edit Panel Mouse \& Key Modifier Shortcuts
⌨️ 🖱️Use the following handy actions to speed up your tasks in the Edit Tab. Note that some behaviors differ between Knob and Slider views for the Edit Panel.
#### On Any Type of Edit Panel Parameter Control (Knob or Slider View):
| **Action**
| **Description**
| **Hover Mouse Cursor**
| Hovering over any parameter knob or slider displays its tooltip description. ![Parameter Tooltip.png](Parameter Tooltip.png) Parameter Description Tooltip
| **Double-Click the Parameter Name**
| Displays the Parameter Panel, which includes a parameter description and adjustable controls. ![Amp Parameter Panel.png](Amp Parameter Panel.png) The Parameter Panel for an Amp's Hype parameter
| **Right-click**
| Displays the parameter's pop-up Action Menu. ![Right Click Parameter Action Menu.png](Right Click Parameter Action Menu.png) Parameter Action Menu
| **Option+Click (macOS)** **Control+Click (Windows** ^**®**^**)**
| Resets the parameter to its initial default value.
| **Shift+Click**
| Enables/disables the parameter for Snapshot Control.
#### Knob View Modifiers/Shortcuts:
| **Action**
| **Description**
| **Command+Click and Drag a Knob (macOS)** **Control+Click and Drag a Knob (Windows)**
| Adjusts the parameter in fine value increments. **Note:**Also works for clicking on the up/down arrow buttons of a numerical parameter value control.
| **Mouse Wheel** **Shift+Mouse Wheel** **or Shift+Trackpad drag**
| When hovering directly over a knob or the vertical panel scrollbar, using the mouse wheel or trackpad adjusts the knob/scrolls the panel vertically. Knob adjustment is in normal value increments. When hovering directly over a knob or the vertical panel scrollbar, using the Shift+mouse wheel or Shift+trackpad adjusts the knob/scrolls the panel vertically. Knob adjustment is in fine value increments.
#### Slider View Modifiers/Shortcuts:
| **Action**
| **Description**
| **Mouse Wheel** **Shift+Mouse Wheel** **or Shift+Trackpad drag**
| When the mouse wheel or trackpad are used ***without*** holding Shift, this scrolls the panel vertically, regardless the mouse pointer position within the Edit Panel. When the mouse cursor is directly over a parameter slider or its numerical value, turning the mouse wheel/dragging on the trackpad adjusts its value. When the mouse cursor is directly over the vertical scrollbar at the right of the Edit Panel, turning the mouse wheel/dragging on the trackpad scrolls the panel contents vertically to access all sliders.
| **Command+Click and Drag a Slider (macOS)** **Control+Click and Drag a Slider (Windows)**
| Adjust the parameter in fine value increments. **Note:**Also works for clicking on the up/down arrow buttons of a numerical parameter value control.
* Hover your mouse cursor over any block in the signal flow to access the **Block Bypass** and **Clear Block** buttons that appear above it:
![Block Hover Buttons](Block Hover Buttons.png)
* Within the app's Inspector edit panel, right-click on an individual parameter slider/knob for additional functions, such as Reset, Controller Assignment, and more.
**Tip: Quickly change an existing block between mono and stereo versions.**Say you have a mono Cosmos Echo with your settings all tweaked, but now want to change it to a stereo Cosmos Echo without losing your settings...
1. Click on the Delay block in the signal flow to select it.
2. Click the mono/stereo selector to the right of the Cosmos Delay model name in the Inspector ![Cosmos Echo Inspector header](Cosmos Echo Inspector header.png) .
3. Tap **Yes** when prompted to convert to stereo.
The stereo version of the model is now loaded with all your applicable parameter values retained! Note that...
* You can do the same to change a stereo effect block to mono.
* Any existing Controller or Snapshot assignments are not retained when changing the model's mono/stereo version.
* Parameters that are unique for either the mono or stereo version of a model will reset to their default values when toggling mono/stereo and back again.
* This option is not available for models that are only offered in mono or stereo, or for Legacy type models.
* Click and drag any block left/right to change its position in a path. Drag a block down from a main path to create a split/parallel path, or drag a block to any other existing path to move it there.
* Right-click on a block to access its **Action Panel** to create Bypass, Controller, MIDI, or Snapshot Control assignments, Copy, Paste, Clear, Add to Favorites, and more.
* Remember to click the toolbar's **Save** **button** ![Preset Save Button.png](Preset Save Button.png) to save your preset to your device's library---see the next section.
#### Using the Focus View
For editing, you can optionally tap the ![Focus View button](FocusButton.png) button within the Inspector to open the **Focus View** screen for visual editing of the current Amp, Cab, or Effect model.\* Much like when using Stadium's Focus View screen, you can drag the target cursor toward any corner of the screen and hear the current model's settings morph in real time toward the pre-determined settings for each. The mid-screen setting represents the model's initial default settings. Please also see [**Focus View**](https://manuals.line6.com/en/helix-stadium/VERSION/the-focus-view.md) for details.
![Focus View - Matchstick Amp.png](Focus View - Matchstick Amp.png)
The application's Focus View (Matchstick 30 amp selected)
^**\***^**Note** : In addition to the right sidebar controls and "Based On" model graphic and info, some model types offer different controls and functions in their [**Focus View**](https://manuals.line6.com/en/helix-stadium/VERSION/the-focus-view.md):
* **Cab** models offer a handy mic position controller for both Cabs; when a Cab IR is loaded, its frequency response plot is displayed.
* **EQ** models display a parametric or graphic EQ interface.
* **Dynamics \> Compressor**models include a Gain Reduction meter.
* **Clones** (Amp, Amp+Cab, Preamp, and Distortion clones) display the clone file's metadata that you optionally entered during its creation. The metadata display is for reference only---the fields are not editable.
#### Using the Controller Assignment Panel
Enable the **Controller Assignments Panel** button ![Automation button.png](Automation button.png) at the top right of the main window to display a controller list view in the lower Edit Panel. Here you can manually create, edit, and reference all Stomp, Bypass, Snapshot, and MIDI controller assignments in one handy view for the current preset. The panel offers two sections: the **Assignment List** at the left, which shows all current assignments, and the **Inspector**at the right, where you can create new automation assignments and access additional options for existing ones.
![Controller-Assignment Panel Screenshot.png](Controller-Assignment Panel Screenshot.png)
The Controller Assignment Panel is displayed
* Click on any block in your signal flow to highlight its existing assignments in the panel (as shown above, a Modulation block is selected and its two assignments are highlighted in the panel's list).
* Use the menu's in the Inspector pane at the right of the panel to edit the selected assignment, or create an assignment for any of the selected block's parameters.
* Right click any assignment in the list at the left to Clear it, or to Clear All the preset's assignments.
### Saving Your Presets
Once you've edited your preset to your liking, save the preset to retain it in your Stadium's Preset Library. Please also see the [**Saving Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/saving-presets-preset-templates.md) page for additional preset and setlist details.
* Click the Save button ![Preset Save Button.png](Preset Save Button.png) at the top of the Home View to open the **Save Preset** dialog.
![Save Preset Dialog.png](Save Preset Dialog.png)
The Save Preset dialog
* To save your changes to the currently saved preset, click the Save button ![Save Button.png](Save Button.png) .
* To name the preset, type in your desired name in the field at the top of the dialog ![Preset Name Field.png](Preset Name Field.png) .
* To save a unique copy of the preset into a different location, select the desired location in the preset list:
* If the selected location is empty, click the **Save As New** button ![The Save As New Buttton](Save As New Buttton.png) to save a copy there.
* If the selected location already includes a preset, click the **Overwrite** button ![Overwrite button.png](Overwrite button.png) to replace the current preset.
* Note that saving a preset into a Setlist location also automatically saves its original preset file within the User Presets list (since Setlists contain only "aliases" that reference their original User Presets).
* To save the preset as a Preset Template, click the **Save Template** button ![The Save Template button](Save Template button.png) and name and save the Template in the Add Template pop-up dialog.
* To exit the Save Preset dialog without saving, click the **Cancel** button ![Canel Save button.png](Canel Save button.png) at the top right of the dialog.
**Note:** Factory Presets are read-only. Therefore, the Factory Presets folder or list is not selectable within the Preset Save dialog. However, you can use the above "Save as New" steps to save a unique, editable copy of any Factory Preset in the User Presets folder.
## Configuring Bypass and Controller Assignments
Within the Helix Stadium application, Bypass and Controller Assignment options are available via right-click Action menus, as described in the following sections. Please also refer to the Stadium device's [**Bypass and Control Assignment**](https://manuals.line6.com/en/helix-stadium/VERSION/bypass-and-controller-assign.md) page for additional details regarding assignment types and behaviors.
### Creating and Editing a Block Bypass Assignment
Right-click on the block for which you want to create or edit a Bypass assignment to open its Action menu.
![A block's Action Panel](AssignToSwitch.png)
A block's Action panel - Assign to Block
* **To assign to a Switch, Pedal, or XY controller:** Choose **Assign to Switch** . In the **Controller Assign** dialog that appears, select the specific switch, pedal, or external controller to which you want to assign the block bypass. To remove an existing Bypass assignment, select "None."
* **To create a MIDI Bypass assignment for the block:** Select **Assign MIDI** from the block's Action menu. In the**MIDI Assign** dialog that appears, choose the desired MIDI Command type and its additional Value or Note options. To remove an existing MIDI Bypass assignment, select "None."
* **To additionally configure the block so that its Bypass is stored and recalled via Snapshots:** By default, the Set the block Action menu's **Snapshot Bypass** switch is enabled ![Snapshot Bypass Switch - enabled](SnapshotBypassSwitch.png) . If you want the block's bypass state to not be stored/recalled with snapshots, disable this switch.
### Creating and Editing a Parameter Controller Assignment
Practically any parameter for any block can be assigned to a switch, pedal, XY Controller, external, or MIDI for remote control. Most assigned command parameters also allow control via Snapshots. These options are configured in the app's Parameter Panel.
1. Click the block you want to create or edit a Controller assignment for.
2. Within the lower right Parameter Panel, right-click on the desired knob (or slider, if using the panel's Slider View) to open its Action menu.
![Assign Controller Menu Command.png](Assign Controller Menu Command.png)
The parameter's Action menu - Controller Assign options
* **To assign to a Switch, Pedal, or XY controller:** Choose **Assign Controller** . In the **Controller Assign** dialog that appears, select the specific switch or controller to which you want to assign. To remove an existing parameter assignment, select "None."
* **To create a MIDI Bypass assignment for the parameter:** Select **Bypass MIDI Control** from the block's Action menu. In the**MIDI Assign** dialog that appears, choose the desired MIDI Command type and its additional Value or Note options. To remove an existing MIDI parameter control assignment, select "None."
* **To additionally configure the parameter so that its values are stored and recalled via Snapshots:** Set the parameter Action menu's**Snapshot Control** switch to its right position to enable it ![the Parameter Snapshot Control switch - enabled](ParameterSnapshotControl.png) .
**Tip:** You can custom-name the label and/or recolor the LED for any assigned Stomp footswitch within the Command Center window (see next section). Right-click on the desired Stomp A or B footswitch within the app's Command Center - Stomp A or Stomp B tab and choose **Label/Color**.
## The Command Center View
This view displays the Command Center window for editing the Command Center options for the current preset. All functions within this window are the same as editing within the Stadium device's Command Center screen. Please refer to the [**Command Center**](https://manuals.line6.com/en/helix-stadium/VERSION/command-center.md) page for details.
![App Command Center View.png](App Command Center View.png)
The Command Center View (Stadium XL)
Configuring a MIDI CC assignment on a pedal controller
**Tip:** To custom-name the label and/or recolor the LED for any assigned Stomp footswitch, right-click on the desired Stomp A or B footswitch within the app's Command Center - Stomp A or Stomp B tab and choose **Label/Color**.
**Tip:** Note that the EXP 1/EXP 2 Pedal controller in the app's Command Center includes the purple and turquoise buttons above it (Stadium XL ![XL Only Icon.png](XL Only Icon.png) only). You can select the purple button and then select the EXP Pedal controller below it to assign a unique MIDI command for EXP 1. Select the turquoise button and select the EXP Pedal controller to assign a unique MIDI Command for EXP 2. (This EXP 1/EXP 2 switch is not available in the Stadium device's Command Center screen.)
![The app's EXP 1 - EXP 2 buttons](Exp1-Exp2 buttons.png)
### Snapshot Control
For Command Center parameters that support it, you can right-click on a parameter slider and toggle the Snapshot Control switch on/off. Enabling Snapshot Control stores its values with snapshots and sends them on snapshot recall. See the [**Command Center**](https://manuals.line6.com/en/helix-stadium/VERSION/command-center.md) page for additional info.
![Command Center Snapshot Ctrl.png](Command Center Snapshot Ctrl.png)
The Snapshot Control switch
## The Global EQ View
This view displays the Global EQ, providing access to the three Global EQs---one for each [**Matrix Mixer**](https://manuals.line6.com/en/helix-stadium/VERSION/matrix-mixer.md) 1/4", XLR, and Phones layer. All functions are the same as editing within the Stadium Device's Global EQ screen. Please refer to the [**Global EQ**](https://manuals.line6.com/en/helix-stadium/VERSION/global-eq.md) page for details.
![Global EQ View.png](Global EQ View.png)
The Global EQ
## Integrated Green Room View
Green Room is the free online community for Helix Stadium Family product users where you can upload, manage, share, store, and buy \& sell presets and other Stadium assets; auto-generate presets; use practice and performance tools; view tutorial videos and articles; hang out in the discussion forums; and more.
Click the ![Green Room button selected.png](Green Room button selected.png) View toolbar button to display the online Line 6 Green Room site live within the Helix Stadium app, which allows you to instantly audition and transfer presets and other assets directly to and from your connected Helix Stadium device. Please see the [**Helix Stadium App \> Green Room View**](https://manuals.line6.com/en/helix-stadium/VERSION/green-room-view.md) section for details.
![Green Room in App.png](Green Room in App.png)
The Green Room view within the Helix Stadium application
