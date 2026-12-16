# Wi-Fi, Ethernet, and Bluetooth
Helix Stadium offers both Wi-Fi and Ethernet for Internet connectivity, allowing you to sign in to your [**Line6.com**](http://line6.com/) account, complete online registration, use the Helix Stadium application wirelessly, and update firmware. Bluetooth^®^ wireless receiver functionality is also available, allowing you to connect a mobile or other Bluetooth streaming device and stream your favorite music to Stadium for jamming along.
**Note:** Connecting Helix Stadium to a macOS or Windows^®^ computer via USB is required for performing [**firmware updates**](https://manuals.line6.com/en/helix-stadium/VERSION/device-firmware-updates-using-the-helix-stadium-ap.md). Optionally, you can use a USB connection instead of Wi-Fi for editing with the [**Helix Stadium application**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md).
## Connecting to Wi-Fi or Ethernet
By default, Helix Stadium is set for automatic assignment and will typically connect automatically to your local Wi-Fi or Ethernet-connected router. The following Wi-Fi IEEE standards are supported:
* 802.11b, 2.4GHz
* 802.11a, 5GHz
* 802.11g, 2.4GHz
* 802.11n, 2.4GHz, 5GHz (Wi-Fi 4)
* 802.11ac, 5GHz (Wi-Fi 5)
If your network is configured for a manual (static) assignment, you can enter Helix Stadium's Ethernet connectivity settings manually, as covered in the [**Manual Network Settings**](https://manuals.line6.com/en/helix-stadium/VERSION/wifi-bluetooth-and-ethernet-connectivity.md#84814470-d45a-40a0-92dc-db4329af21de) section below.
### Connecting to a Wi-Fi Network
Tap the **Main Menu** button ![The Main Menu button](MainMenuButton.png) and select **Wi-Fi** ![Wi-FiMenuButton.png](Wi-FiMenuButton.png) to open the connection dialog.
1. If not already enabled, toggle the Wi-Fi switch ![Wi-Fi_Switch.png](Wi-Fi_Switch.png) to its right position to scan for available Wi-Fi networks and select ![NetworksButton.png](NetworksButton.png) , as shown below.
![WiFiConfig.png](WiFiConfig.png)
Wi-Fi is enabled and has scanned and listed several available networks
2. Tap on the Wi-Fi network you wish to join, type in your Wi-Fi password using the on-screen keyboard, and tap **Join**.
3. You'll be automatically connected; a blue Wi-Fi icon indicates the joined network ![JoinedWiFi.png](JoinedWiFi.png) .
* The joined Wi-Fi network is remembered so that you'll be automatically logged in and connected in the future when powering on Stadium if the network is within range.
* When joined, the current IP address is listed at the bottom of the right sidebar for your reference. (This IP address for your Helix Stadium can be used for manually connecting with the [**Helix Stadium application**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md), if necessary.)
* To disconnect, select the current network and tap the sidebar's **Disconnect** button. If desired, tap on a different Wi-Fi network in the list and repeat step 2.
4. Once a network has been joined, it is added to the **Known** networks list, viewable by tapping ![Knownbutton.png](Knownbutton.png) .
* To disconnect and prevent a Known Wi-Fi network from being joined automatically, select the network within the Known list and tap ![Forget Network button](ForgetNetwork.png) . Alternatively, tap ![Forget All Networks button](Forget All Networks button.png) to forget all Known Wi-Fi networks.^\*^
^**\***^**Note:** Once "forgotten," a Wi-Fi network is removed from the ![Known button](Knownbutton.png) list---tap ![Rescan Network button](RescanNetwork.png) to find it again, if necessary. You can rejoin the network manually by selecting it from the Networks list and repeating the above steps.
### To Connect to a Network Using Ethernet
As an alternative to Wi-Fi, you can use an Ethernet connection to join a network for Internet access.
* An Ethernet to USB-A adapter is required (sold separately). With Helix Stadium powered on, connect from your router's Ethernet port to the Helix Stadium device's **USB-A port**. (Note that the Helix Stadium USB-C port does not support Ethernet connectivity.)
* In most cases, you should be connected automatically to the network with the default "Auto" settings. You'll see an alert at the top of the Stadium Main Display if the connection is successful ![EhternetConnectedAlert.png](EhternetConnectedAlert.png) .
* Helix Stadium will automatically connect to the network when powered on, provided the Ethernet cable is connected.
* If you disconnect the Ethernet cable, you'll see an alert to let you know you are no longer connected ![EhternetNotConnectedAlert.png](EhternetNotConnectedAlert.png) .
* If the network requires "static" connectivity settings, you can set these manually---see the following section.
### Manual Network Settings
If your network or router is configured for a "static" IP address, Subnet Mask, Gateway, and/or DNS Server, you can use the Ethernet connection and set these options manually. Note that you'll need to obtain the necessary settings values from your router settings or from your network administrator.
1. Tap the **Main Menu** button ![The Main Menu button](MainMenuButton.png) and select **Ethernet** ![Ethernet Menu Button](EthernetMenuButton.png) to open the configuration dialog.
2. In the Ethernet configuration dialog, tap the ![Manual Button](ManualButton.png) button for the Configure IPv4 and/or Configure DNS, and tap the Edit button ![EditButton.png](EditButton.png) to enter the custom values. Tap ![Apply Button](ApplyButton.png) when settings are complete.
![EthernetConfig.png](EthernetConfig.png)
The Network Configuration dialog - Manual settings
## Bluetooth
functions as a Bluetooth receiver, allowing you to stream audio playback from your Bluetooth mobile device wirelessly. This is a great feature for playing music from your phone or tablet to jam along, or during breaks in your live show. You'll initially need to "pair" your mobile player device to Helix Stadium. The process is similar to pairing with other Bluetooth receiver devices.
1. Tap the **Main Menu button** ![The Main Menu button](MainMenuButton.png) and select **Bluetooth** ![The Bluetooth Menu Button](BluetoothMenuButton.png) to open the Bluetooth connection dialog.
* Set the Bluetooth switch to the right position ![BluetoothEnable.png](BluetoothEnable.png) to enable Bluetooth on Helix Stadium.
![Bluetooth_EnableDialog.png](Bluetooth_EnableDialog.png)
Enabling Bluetooth for Helix Stadium
2. Once enabled, Helix Stadium becomes discoverable as a Bluetooth receiver device by your mobile devices. Go into the Settings \> Bluetooth screen on your mobile device and enable Bluetooth. Note that Stadium's discoverability will time out in 30 seconds if you do not establish a Bluetooth connection.
3. Your mobile device should automatically scan and find Helix Stadium, which will appear on your mobile device's screen matching the "Discoverable as" number (XX:XX:XX) shown in Stadium's Bluetooth connection dialog. Select Helix Stadium on your mobile device.
4. Both your mobile device and Stadium will prompt you with a Pairing Request that displays a unique 6-digit PIN. Verify the 6-digit pin number matches within these prompts, select **Pair** on your mobile device, and tap ![Pairbutton.png](Pairbutton.png) on Stadium's prompt to accept. For security, only allow pairing with a Bluetooth device that you recognize and only when the PIN number matches on both.^\*^
![BluetoothiPhonePin.png](BluetoothiPhonePin.png)
Mobile device pairing - PIN prompt (Apple iPhone^®^)
![StadiumPINPrompt.png](StadiumPINPrompt.png)
Helix Stadium pairing - PIN prompt
^**\***^**Note:** This Bluetooth PIN number is a separate PIN from the one used for establishing network remote access from the Helix Stadium application to Helix Stadum. Please see [**Global Settings \> Preferences \>**](https://manuals.line6.com/en/helix-stadium/VERSION/global-settings.md#globals-preferences) **Remote Access** for details.
5. Once pairing completes, you'll see your mobile device listed in the "Connected to" field on the Stadium screen.
![Bluetooth_PairedDialog.png](Bluetooth_PairedDialog.png)
Bluetooth connection information
You can now start audio playback on your mobile device, and it will be received by Helix Stadium. Use the Bluetooth level fader in the [**Matrix Mixer**](https://manuals.line6.com/en/helix-stadium/VERSION/matrix-mixer.md#0abeddf8-b22b-47f6-9d7b-25956075f7be) to adjust the Bluetooth audio volume independently for each stereo output (1/4", XLR, and Phones out).
**Additional Bluetooth connection options are available in the window's sidebar:**
* **Auto-Connect:** Enable ![AutoConnect.png](AutoConnect.png) to connect your mobile device for future use of Stadium automatically. Set the Auto-Connect switch to the right position to enable it.
* **Disconnect:** Tap ![Disconnect.png](Disconnect.png) to disconnect your device for now, but may want to connect it at another time.
* **Forget Device:** Tap ![ForgetDevice.png](ForgetDevice.png) to disable the pairing between your current device and Stadium. If you use this option, you will need to repeat the preceding pairing steps to reconnect your device.
* **Forget All:** Tap ![ForgetAll.png](ForgetAll.png) if you have multiple devices paired with Stadium and you wish to unpair from all.
