 Breadcrumbs
# [] Cabs and Cab IRs
By default, adding an Amp block automatically adds a matching cab block to ensure you attain the complete sound of a physical amp and speaker cabinet. However, Helix Stadium also works great with real power amps and wooden cabinets, in which case you should avoid adding a redundant Cab block to your signal flow. Read [**this blog**](https://blog.line6.com/2023/09/15/eric-klein-at-least-half-of-your-modelers-sound-is-determined-by-your-playback-system/) for more info.
Unlike in the world of physical amplifiers, Helix Stadium makes it easy to audition a multitude of classic and modern speaker cabs, with swappable mics and numerous parameters to tweak them further. You can also load Cab IRs (Impulse Responses) with or in place of Stadium’s Cabs. A Cab block consists of any two of the following:
-
Guitar Cab
-
Bass Cab
-
IR (Impulse Response)
[[panel-content]]
**Tip! **For the complete, current lists of all Amp, Cab, and Effect Models included in Helix Stadium family products and the original gear they are based on, please see the [**Helix Stadium Models**](https://line6.com/helix-stadium-models/) on the Line 6 website.
### [Selecting-a-Cab-or-Cab-IR] Selecting a Cab or Cab IR
By default, when you add an Amp block to a preset, a Cab block is automatically added to its right, and the “matched” Cab appears in the left tab of the Cab block. To disable this behavior, from the Model List > Amp’s sidebar, **tap the Add Cab Block ** <IMG ae65ee85_AddCabSwitch.png 130x27 alt='the Add Cab Block Switch'> ** toggle off.** See the [**Amp & Preamp Models**](/en/helix-stadium/live/amp-blocks) page.
[[panel-content]]
**Note:** Amp Clone blocks do not offer the Add Cab Block option. If your Clone is captured from an amplifier signal without a speaker cab simulation or IR, you’ll want to manually add a Cab block (see below) following the Amp Clone block for a complete amp and cab tone.
You can also add a Cab block manually:
1.
**From the Home screen, tap an empty location on a path.** Block categories appear in the inspector. <IMG 0250dbe9_CabModelCategoryButton.png 640x100 alt='CabModelCategoryButton.png'> Quick block selector (None block selected on the Home > Edit screen)
1.
**Tap the Cab button to open the Model List.** Tap the list view button <IMG 589dd017_0741c0b3-2e8b-4b66-9b63-573c952cf7a9 250x54 alt='List-Gallery Selector'> to choose to view more items in a condensed list (below left) or fewer items as large images in a grid (below right). <IMG df028af1_ModelList_Cabs.png 640x400 alt='The Model browser,Cab category selected, List View'> Model List > List view <IMG 5eed52d5_ModelBrowser_Cab_Gallery.png 640x400 alt='The Model browser,Cab category selected, Gallery View'> Model List > Grid view
1.
**Swipe the list up or down (or turn the Lower Knob) to find the desired item.**
-
Tap GUITAR CAB, BASS CAB, or CAB IR in the sidebar to quickly scroll the list up or down to that subcategory.*
[[panel-content]]
*******Note:** It is only possible to select **NO CAB** for the 2nd Cab slot.
1.
**Tap to select the item and press Home ** <IMG db793063_26164df5-a62f-45b2-9a81-9c206add3cc6 97x84 alt='Home button'> ** (or tap the Inspector header) to close the Model List. Alternatively, double-tap to select the item ****and**** close the Model List.**
1.
To add a second Cab or Cab IR to the block, **tap the 2nd cab slot (in the right half of the Inspector Header) and repeat steps 3 and 4 above.**
[[panel-content]]
**Note:** The Cab block’s **Amp > Cab Link** toggle (found in the Cab’s Focus view sidebar) automatically selects a matching Cab model when the linked Amp model is changed, but only applies when a Cab block is added via the[** Add Cab Block toggle**](/en/helix-stadium/live/cab-blocks).
## [[mediaInline]-Cabs] <IMG d8997cc3_Cab%20Category%20Button.png 69x50 alt='Cab Category Button.png'> Cabs
Each Cab in Helix Stadium is comprised of thousands of IRs. Cab blocks are unique in that they can contain one or two Cabs or Cab IRs (or one of each).
-
When one Cab or Cab IR is loaded, the Cab block sums its incoming signal to mono.
-
When two Cabs or two Cab IRs (or one of each) are selected in a single Cab block, the Cab block is stereo in and stereo out.
-
Also see the [**Signal Path Routing**](/en/helix-stadium/live/signal-path-routing) page for tips on mono/stereo routing.
### [Hybrid-Cabs-from-Helix/HX] Hybrid Cabs from Helix/HX
Helix Stadium does not include the older Hybrid Cab models from Helix/HX (pre-3.50 firmware). When importing a Helix/HX preset into Helix Stadium, any Hybrid Cab blocks are automatically converted to a new Cab. They may sound better right from the get go, but note that they will likely sound different.
### [Cab->-Focus-View] Cab > Focus View
When a Cab block is selected on the Home > Edit screen, **tap the Focus icon ** <IMG c2718ce3_Cab_FocusButton.png 57x56 alt='The Cab Focus button'> ** in the Inspector to open Focus view. Tap and drag the Mic to set its Position and Distance relative to the Cab speaker, just as you would in the studio. Tap the 0°/45° toggle to set the Angle.** These parameters, along with all other Cab parameters, can also be adjusted within the Inspector at the bottom of the screen.
When a Cab IR is selected, Focus view shows a static frequency plot of the IR file for reference, along with **User Default**, **Factory Default**, and **Add to Favorites** sidebar options, as described below. Please see the [**Cab IRs**](/en/helix-stadium/live/cab-blocks#cab-irs) section below for more about using IRs. <IMG ab098b13_MicEditor_Annotations.png 640x400 alt='The Cab block Focus View, Cab Model selected'> The Cab model’s Focus view <IMG 84b760d8_FocusView_IR.png 640x400 alt='FocusView_IR.png'> The Cab IR’s Focus View
 /
 <IMG 2898b27a_01.png 34x33 alt='Item 01'> **Focus:** While Focus view is shown, the icon appears white <IMG 2be66a0f_FocusButtonWhite.png 33x32 alt='FocusButtonWhite.png'> . Tap to exit Focus view.
 <IMG 0d08750c_02.png 34x33 alt='Item 2'> **Cab or Cab IR:** Since a Cab block offers two tabbed slots, tap the desired slot to view its parameters. Loading a Cab IR is slightly different than loading a Cab—please see the following section on [**Cab IRs**](/en/helix-stadium/live/cab-blocks#cab-irs).
 <IMG eba6d413_03.png 34x33 alt='Item 3'> **Mic:** Tap and drag the mic to adjust the Position and Distance parameters.
 <IMG 5d4f5636_04.png 34x33 alt='Item 4'> **Angle:** Tap to set the preferred mic angle—0° or 45°
 <IMG 80c393ea_05.png 34x33 alt='Item 5'> **Sidebar:** Several additional options are available here for the selected Cab model/Cab IR.
-
**User Default:** If you find yourself constantly re-tweaking your commonly-used Cabs the same way, **Tap User Default ** <IMG 25c650b6_UserDefault.png 190x55 alt='User Default command'> ** to save the Cab’s settings as its new defaults, so it always shows up the way you want.** See [**Creating User Defaults**](/en/helix-stadium/live/building-and-editing-tones#user-default).
-
**Factory Default:** If you’ve stored User Default settings for the selected Cab model or Cab IR, **tap Factory Default ** <IMG 0cd15bb1_FactoryDefault.png 213x47 alt='Factory Default command'> ** to return it to its original default settings for all future uses**.
-
**Add to Favorites:** Once a Cab block is configured to your liking, add it as a Favorite to easily recall it for future presets. See [**Adding a Favorite**](/en/helix-stadium/live/favorites).
-
**Amp>Cab Link:**** ** <IMG de9d5fea_Amp-CabLinkSwitch.png 246x40 alt='Amp-CabLinkSwitch.png'> By default, changing an Amp model will automatically recall a “matched” cab for the left tab of its linked Cab block. When an Amp and Cab block are linked, selecting one of them will display a gold link icon (see below). When off, changing Amp models does not affect the Cab block. (Note that Amp > Clone type blocks cannt be linked to Cabs.) <IMG df8d7200_LinkedAmpCab.png 93x49 alt='LinkedAmpCab.png'> “Linked” Amp and Cab blocks
-
**Amp>Cab Link** is only active when you add the Amp & Cab with the Amp Model List’s [**Add Cab Block**](/en/helix-stadium/live/amp-blocks) toggle. Note that Amp>Cab Link is also not active when an Amp or Amp+Cab Clone is selected in the Amp block.
-
The Cab block’s right tab Cab model remains unchanged when **Amp>Cab Link** is enabled unless you also have **Cab>Cab Link** enabled (see the next item).
-
**Cab>Cab Link: Tap**** ** <IMG 0d9e1941_Cab-CabLinkSwitch.png 239x41 alt='Cab-CabLinkSwitch.png'> ** on to link both sides of a Cab block.** When on, changing the left cab automatically loads the same cab on the right. This can be helpful when you want the same cab but different mics, or the same cab and mic but different mic positions or distances.*
-
Changing the right Cab does not affect the left Cab.
## [Cab-Parameters] Cab Parameters <IMG 2f2c174f_CabParameters.png 640x95 alt='CabParameters.png'> Cab parameters in the inspector (left cab selected)
[[panel-content]]
**Tip:** Cab blocks offer a lot of choices and possible speaker and mic combinations. Once you’ve edited and configured a Cab block exactly how you like, it is a good idea to add it as a Favorite so you can easily use it for future presets. See [**Adding a Favorite**](/en/helix-stadium/live/favorites).
[[panel-content]]
**Tip: **Tap any Cab parameter in the Inspector to open its [**Parameter Panel**](/en/helix-stadium/live/building-and-editing-tones#a40a6151-8ad3-457a-a0bc-e65f4bc8aa32), where you’ll find a handy description.
[[panel-content]]
**Note:** The following is the list of parameters offered when a Cab Model is selected. Cab IRs offer their own set of parameters—see the [**Cab IR Parameters**](/en/helix-stadium/live/cab-blocks#24a57b1c-bae4-41db-ac32-a5d9ff67210d) section.
| |
**Cab Parameter** |
**Description**
| |
**Bypass** |
**Tap** <IMG 0c2c69fa_CabBypassButton.png 54x55 alt='CabBypassButton.png'> **in the inspector to turn the block on and off, independent of any footswitch assignment.**
**Note: **A Cab block’s Bypass is not automatically assigned to a Stomp mode footswitch. But you can manually assign any Cab block by selecting the block within the signal flow, touching a Stomp mode footswitch, and tapping Assign Block when prompted.
| |
**Mic** |
Selects the mic pointed at the cabinet. (Guitar and Bass cabs have different sets of mics available; see [**Cab Mics**](/en/helix-stadium/live/cab-blocks#cab-mic-models).) Mic selection can have as big an impact on your tone as tweaking the Amp’s tonestack or even applying an EQ block, so experimentation is key here.
| |
**Position** |
Sets the lateral location of the mic in relation to the speaker cone, from the center of the speaker to the edge. The “Cab Edge” value may appear in a different location depending on the selected cab.
| |
**Distance** |
Sets the distance of the mic from the speaker. Choose from 1.00” to 12.00” in 1/4” increments.
| |
**Angle** |
Sets the angle of the mic relative to the front of the speaker cabinet. 0 degrees is pointing directly at the speaker; 45 degrees is pointing off-axis.
| |
**Low Cut** |
Applies a low cut (high pass) filter, letting you remove all audio below a certain frequency. May be useful in removing undesirable low end rumble.
| |
**High Cut** |
Applies a high cut (low pass) filter, letting you remove all audio above a certain frequency. May be useful in removing high end harshness.
| |
**Level** |
Sets the overall level of the Cab. Use to adjust level against the other side of the Cab block.
| |
**Pan** |
Controls the panning of the Cab between the left and right channels. For stereo setups, the Cab block can sound much wider if the two sides are panned opposite of one another (“Left 100” and “Right 100”).
**Note:** It is best to keep this set to Center when using a single Cab or when mono output is desired.
| |
**Delay** |
Delays the signal slightly to purposely impart a bit of phase incoherence or at higher values, increase the Cab block’s apparent stereo width (or at extreme values, a bit of doubling effect). A little goes a long way here. When set to “Auto” (all the way left, before 0.0 ms), it approximates the delay through the air when changing the mic Distance parameter. For most use cases, however, we recommend leaving Delay set to “0.0 ms.”
## [Cab-IRs] Cab IRs
Instead of Cabs, you can load one or two Cab IRs to a Cab block. **Impulse Responses**, or “**IRs**” are mathematical functions representing the sonic measurements of audio systems (in this case, speaker cabinet and mic combinations)—resulting in very short audio files that can then be loaded into an IR loader to provide a virtual recreation of the entire system—cabinet, speaker, mic, and perhaps even some post-processing like EQ. This process of “capturing” speaker cabs as IRs has made it possible to have an endless number of combinations of speakers, cabinets, microphones, mic placement, etc., for use with Helix Stadium and other amps and devices. Helix Stadium can load thousands of Cab IRs in nested folders, organized however you like.
### [Importing-IRs] Importing IRs
Importing IR files is easily accomplished using the free **Helix Stadium application** for macOS and Windows® computers. Please see the **Helix Stadium Application -** [**Importing IR Files**](/en/helix-stadium/live/librarian-view#importing-irs) section.
[[panel-content]]
**Note:** A maximum of 2,048 IRs can be stored on a Helix Stadium device. If you import several hundred IR files or more in one session, the next time you power on Helix Stadium, it may take a few extra minutes to complete initial indexing for the IR Library. Subsequent startups will not require this additional indexing time. Remember that you can use the Helix Stadium app to Export IR files to your computer to store them there, and delete them from Stadium if you’re accumulating too many on the device.
**Helix Stadium supports IRs in WAV (.wav)** **format**. Regardless of the source WAV file’s length, sample rate, bit depth, and mono/stereo format, Cab IRs are processed internally as 2048-sample, 48kHz, 32-bit float, mono files.
[[panel-content]]
**Tip:** WAV IR files supported by Helix®, HX®, POD® Go devices, as well as Helix Native and Metallurgy® software, are also compatible with Helix Stadium.
### [Loading-an-IR-within-a-Cab-Block] Loading an IR within a Cab Block
Once you’ve imported IRs into Helix Stadium, you can select, audition, and load an IR within the Model List.
1.
**With a Cab block selected, tap the left or right side of the Inspector header to open the Model List (also see the next section).**
1.
Tap **Cab IR ** <IMG 68e607cc_CabIR_Sidebar.png 148x43 alt='Cab IR Sidebar'> in the sidebar to scroll to the bottom of the list, then tap on **2048 IR** <IMG 71d8ee20_IRSelect.png 107x85 alt='IRSelect.png'> ** (below left).**
1.
**Tap on the pink <EMPTY> box to open the USER CAB IRs file browser. Navigate the browser to find the IR you want and tap to audition it (below right). Return to the Home > Edit screen once you’ve selected the desired IR file.**
-
To clear the IR file from the Cab, tap the small X icon in the pink box <IMG c309ea48_CabIRLoadedTab.png 287x34 alt='CabIRLoadedTab.png'> . <IMG 33a96d25_IR_CategorySelect_Gallery.png 640x400 alt='The Model Browser showing the Cab IR category'> Model List > Cab > IR <IMG 5f4b82c3_CabIRList.png 640x400 alt='CabIRList.png'> Selecting an IR file from the User Cab IR list
### [The-USER-CAB-IR-List] The USER CAB IR List <IMG 65c7d27a_IRBrowser_Annotated.png 664x420 alt='IRBrowser_Annotated.png'> The Cab IR File List offers the following options
 <IMG 2898b27a_01.png 34x33 alt='Item 01'> **Search Field:** Tap to type a search term in this field to filter the list of IRs.
 <IMG 0d08750c_02.png 34x33 alt='Item 2'> **User Cab IRs Folder:** Tap on this folder in the left column to display the list of all your imported User Cab IR files within the middle column.
 <IMG eba6d413_03.png 34x33 alt='Item 3'> **Cab IR list:** Once IR files have been imported into Helix Stadium, the middle column shows your library of User Cab IRs.
 <IMG 5d4f5636_04.png 34x33 alt='Item 4'> **Sidebar:** Allows you to manage your IR files.
**Manage Files:** Tap <IMG 636e0fdd_ManageFildesCommand.png 97x24 alt='ManageFildesCommand.png'> to show a list of options in the sidebar to manage the IR files. Check the box to select one or more IRs to apply the sidebar commands, as shown below. <IMG 2d5ff38b_ManageIRs.png 640x400 alt='ManageIRs.png'> The Manage IRs option is selected, allowing IRs or subfolders to be checked
-
**Select All**: “Checks” all IRs in the list.
-
**Deselect All**: “Unchecks” all checked IRs in the list.
-
**Copy Files**: Copies all checked IR files to the clipboard, letting you copy one or more User IRs and then **paste** them into a different folder or subfolder.
-
**Paste Files**: Pastes the clipboard contents into the currently selected folder or subfolder.
-
**Move to Folder**: Allows you to select one or more IRs and move them from their current list location into a selected subfolder.
-
**Delete Files**: Permanently clears the selected User IR(s) from Helix Stadium.*
[[panel-content]]
*******Important! **Deleting an IR file from the IR Library that is used within any saved preset will result in the preset’s Cab block changing to “UNRESOLVED,” with no IR loaded in the respective tab. Tap the UNRESOLVED tab and choose a new IR or Cab model, then save the preset to retain your change.
Make sure to keep backup copies of all your purchased IR files before deleting them from Helix Stadium!
 /
**Rename File/Rename Folder**: Tap <IMG 87b1e085_RenameFileCommand.png 96x30 alt='RenameFileCommand.png'> to rename the current IR file or subfolder with your own custom name.
**New Folder**: Tap <IMG b492817f_NewFolderCommand.png 94x22 alt='NewFolderCommand.png'> to create and name a new empty subfolder. Use the **Manage Files** functions to copy or move IRs into the subfolders you create.
**Snapshot Control:** By default, this switch is **Off**. Toggle the switch to its right position to **On ** <IMG f407caa0_SnapshotCtrlSwitch.png 135x22 alt='Snapshot Control switch - on'> . When enabled, loading a different IR file in the current tab will be stored and recalled per snapshot for the preset.
 <IMG 80c393ea_05.png 34x33 alt='Item 5'> **Inspector**: Displays two Cab tabs and parameters for the selected tab.
-
**Cab/IR Tabs:** A Cab block always lets you load two Cabs or two Cab IRs (or one of each). In the image above, the left tab has the Cab IR “LRS GOLD 1PC4” loaded, and the right tab is empty (No Cab).
-
**Focus Icon:** **Tap to open Focus view. Tap and drag the Mic to set its Position and Distance relative to the Cab speaker, just as you would in the studio. Tap the 0°/45° toggle to set the Angle. **See [**Focus View**](/en/helix-stadium/live/the-focus-view).
### [Cab-IR-Parameters] Cab IR Parameters
| |
**Cab IR Parameter** |
**Description**
| |
**Low Cut** |
Applies a low cut (high pass) filter, letting you remove all audio below a certain frequency. May be useful in removing undesirable low end rumble.
| |
**High Cut** |
Applies a high cut (low pass) filter, letting you remove all audio above a certain frequency. May be useful in removing high end harshness.
| |
**Polarity** |
Inverts the polarity of the signal. Using two Cab IRs from different 3rd party vendors or trying to blend a Cab with a Cab IR can sometimes result in a thin or anemic sound. Try setting Polarity to “Inverted” to see if it helps.
| |
**Delay** |
Delays the signal slightly to time-align with the other side of the Cab block (helping to avoid phase issues). It can also be used to purposely impart a bit of phase incoherence or at higher values, increase the Cab block’s apparent stereo width. A little goes a long way here.
| |
**Mix** |
Controls the blend between the incoming “dry” signal and the Cab IR-processed “wet” signal. A 0%, no IR is heard; at 100%, no dry signal is heard. Normally, this should be left at 100%.
| |
**Level** |
Sets the overall level of the Cab IR. This can be handy for balancing the level with the other Cab or Cab IR in the Cab block.
| |
**Pan** |
Controls the panning of the IR between the left and right channels. For stereo setups, the Cab block can sound much wider if the two sides are panned opposite of one another (“Left 100” and “Right 100”).
