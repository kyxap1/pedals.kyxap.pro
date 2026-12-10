 Breadcrumbs
# [] Presets, Setlists, and Templates
Please check out the video below for an overview of Presets, Setlists, and Preset Templates. Then, consult the sections on this page and the following sub-pages for additional details. [
https://youtu.be/dv2XdyJ8WxI ](https://youtu.be/dv2XdyJ8WxI)
[[panel-content]]
**Looking for more presets?** Visit the [**Line 6 CustomTone**](https://line6.com/customtone/) free community site where you can download Helix Stadium presets and clones, as well as upload and share your own creations! [ <IMG e06a8ff9_CutomTone.png 419x231 alt='CutomTone.png'> The Line 6 CustomTone site
## [About-Presets] About Presets
 <IMG 5ef3dab6_Stadium_ListPreset.png 97x118 alt='Stadium_ListPreset.png'> A **preset** is capable of storing all signal flow blocks on the Home > Edit screen and their settings/routings, all Snapshot assignments, all Bypass and Controller assignments, all Command Center assignments, any Preset Info notes, and which preset clip to play (if any). Essentially, a single preset can store a significant amount of data about how your tone sounds, feels, behaves, and is controlled.
 <IMG 802b3bec_FactoryPresetFolderIcon.png 44x43 alt='Factory Preset Folder Icon'> Helix Stadium includes a number of presets in the **FACTORY PRESETS** folder to get you started.
[[panel-content]]
**Important!** Presets in the FACTORY PRESETS folder cannot be overwritten or deleted by the user, and Line 6 reserves the right to expand, reorder, remove, and/or improve factory presets for future firmware updates. However, you can save any factory presets (heavily tweaked or otherwise) into the USER PRESETS folder. See [**Saving Presets**](/en/helix-stadium/live/saving-presets-preset-templates).
 <IMG 7aa9feb2_UserPresetFolderIcon.png 47x53 alt='User Preset Folder Icon'> Helix Stadium has 512 empty preset locations in the **USER PRESETS** folder. This should be plenty of space to store your sonic madness, but if 512 isn’t enough, note that you can save a virtually unlimited number of presets on your computer—or back them up to a microSD card (sold separately).
 <IMG 748d93fa_Preset%20Template%20icon.png 39x42 alt='Preset Template icon'> Several preset **templates** are provided as a starting point every time you [**create a new preset**](/en/helix-stadium/live/presets#dc039ba0-865f-4b27-85d5-a7faa5346d43) and primarily deal with different routing scenarios, like parallel paths, 4-Cable Method, Super Serial (one massive path with 46 processing blocks), and more. Other than the “Empty Preset” template, you can overwrite all of these. You can also create and [**save your own preset templates**](/en/helix-stadium/live/saving-presets-preset-templates#saving-template)—with your most used models, preferred signal routing, custom Command Center mapping, etc.—which is much faster and easier than recreating everything from scratch.
 <IMG aaecff3b_SetlistFolderIcon.png 41x45 alt='Setlist Folder Icon'> A **setlist** is simply a collection of presets. (Well, actually preset aliases <IMG 5c5bde4a_List_PresetAlias.png 58x43 alt="A setlist's alias preset icon."> . Read the important note below.) Setlists let you easily curate lists of existing user presets and place them in any order. This can be helpful when you have different preset arrangements for your various live gigs, rehearsals, and/or studio sessions.
You can create up to 122 setlists, each accommodating 1 to 128 presets.
[[panel-content]]
**Important!** Setlists only contain aliases of (or pointers to) presets within the USER PRESETS folder; they do not contain preset files themselves. Therefore:
-
If you rename or save changes to any preset, all presets with the same name—in every setlist plus the USER PRESETS folder—will also change.
-
If you delete a preset from the USER PRESETS folder, all setlist presets (aliases) that reference it are cleared. If you clear a preset (alias) from a setlist, however, it is not deleted from the USER PRESETS folder or any other setlists.
-
If you save a new preset directly to any setlist, it also automatically appears in the USER PRESETS folder.
If you think about it, this is a good thing, because if a preset exists across multiple setlists, you only have to tweak it once—all instances will be updated because they’re really the same preset, just appearing in multiple locations. Just remember that if you want to save changes to a preset without messing with the others, **tap Save As from the Save screen and change the name**, just like you would with files on your computer. See [**Saving Presets**](/en/helix-stadium/live/saving-presets-preset-templates).
As a general guide, use the USER PRESETS folder to create your presets, and reserve setlists for placing those presets in a specific order for your performances, rehearsals, and recording sessions.
[[panel-content]]
**Tip:** You can also use the [**Helix Stadium application**](/en/helix-stadium/live/helix-stadium-edit-application) to import, export, and manage presets (including preset templates, setlists, favorites, and Cab IRs), allowing you to create virtually unlimited libraries on your computer.
## [Importing-Helix-Stadium-Native-Plugin-Presets] Importing Helix Stadium Native Plugin Presets
Presets saved in the Helix Stadium Native plugin are created as the same (.hsp) file type and are compatible with Helix Stadium devices, with no translations necessary. Likewise, Helix Stadium device presets can be loaded in the Helix Stadium Native plugin. Use the free Helix Stadium application’s import and export features to share your presets between the plugin and device. Also, see the [**Helix Stadium App > Librarian View**](/en/helix-stadium/live/librarian-view).
[[panel-content]]
**Important! **There are a few requirements for sharing presets between the Helix Stadium Native plugin and Helix Stadium devices:
-
Helix Stadium application version 1.3.3 (or later) and Helix Stadium device firmware v1.3.2 (or later) are required for preset compatibility.
-
Any Automation Assignments in a Helix Stadium Native preset are cleared when the preset is imported into Helix Stadium hardware since they are unsupported. (All Snapshot and MIDI CC Assigments are retained and are functional on the hardware.)
-
The Helix Stadium Native plugin includes a feature to turn its “Hardware Compatibility Mode” **Off**. Presets created with the option disabled that exceed the hardware block and/or DSP limits (e.g., if the preset is saved with more than 2 Amp blocks per path) can only be used in the plugin, and cannot be imported by the Helix Stadium application. An error is displayed in the Helix Stadium app when attempting to import a preset that exceeds the hardware limits, as shown below. <IMG f4fb6f80_Error_HardwareCompatPreset.png 245x178 alt='Error_HardwareCompatPreset.png'> Hardware Compatibility error
-
All IRs, Clones, and Favorites are referenced independently by the Helix Stadium Native plugin. Therefore, all IR, Clone, and Favorite files need to be imported manually into the plugin’s libraries. Please see the [**Helix Stadium Native Owner’s Manual**](https://line6.com/support/manuals/helix-stadium-native).
-
Helix Stadium hardware presets can also be used in the Helix Stadium Native plugin.
-
The hardware’s Send, Return, FX Loop, and Looper type blocks function only on Helix Stadium devices. Therefore, these block types will be unavailable in the preset when opened in the plugin (but are retained with the preset). All other blocks remain functional.
-
All hardware switch, expression pedal, and trigger-type Controller Assignments are removed from the preset when the preset is loaded in the plugin.
-
Stadium hardware presets can be exported directly from the Helix Stadium app into the Helix Stadium Native plugin’s Presets folder, making them immediately available in its Preset Browser. By default, the plugin’s Presets folder is in Documents > Line 6 > Helix Stadium Native > Presets.
## [Importing-Helix/HX-Presets] Importing Helix/HX Presets
Helix Stadium can import presets and favorites from Helix Floor, Helix Rack, Helix LT, Helix Native, HX Effects, HX Stomp, and HX Stomp XL, as long as the hardware is running 3.50 or newer firmware or software when exporting them. There are some caveats, however; see the important yellow box below for preparing your Helix/HX assets.
[[panel-content]]
**Important!** Before transferring your presets, setlists, favorites, and/or IRs from Helix/HX to Helix Stadium, there are several things to be aware of:
-
As of this writing, Helix Marketplace premium presets and IRs are not supported. They will be, but unfortunately, we have no timeline to share.
-
Helix Stadium and the Helix Stadium application save and export all presets in a new (.hsp) preset file format, and model Favorites in a new (.hsf) file format. Therefore, any imported Helix/HX/Helix Native preset (.hlx) and Favorite (.fav) files are no longer “back-compatible” with the original device or software once exported from Helix Stadium. **Please be sure to create and retain backups of your original presets to maintain compatibility with these earlier products, as covered in the Helix/HX and HX Edit Owner’s Manuals, available at **[**https://line6.com/support/manuals/**](https://line6.com/support/manuals/)**.**
-
Your Helix/HX multieffect (or Helix Native plugin) must be updated to 3.50 or higher before exporting presets or setlists. There’s no guarantee that presets exported from earlier firmware will bring all the blocks forward. Note that some presets on CustomTone.com may have been exported from earlier firmware and may not appear as intended. But if you load them into Helix/HX (running 3.50 or newer firmware) and then export, they should work fine.
-
Helix Stadium can load individual presets, entire setlists, favorites, and IR (.wav) files from Helix/HX. It cannot load an entire Helix/HX backup file.
-
The older Hybrid cab engine from Helix/HX is not included in Helix Stadium. Any Helix/HX presets with Hybrid cabs will automatically load an equivalent new cab, which will sound different.
-
Helix/HX IR blocks are not fully restored upon import into Helix Stadium, due to its all-new, much more powerful file system. (The Cab block is set to the Cab IR subcategory, but no IR file is automatically loaded.) You will need to manually [**select an IR file**](/en/helix-stadium/live/cab-blocks) from the Cab > Cab IR List in Helix Stadium.
-
1024-sample IRs from Helix/HX are converted to 2048-sample.
-
Helix Stadium does not include four EQ types from Helix/HX: **Simple EQ**, **Low and High Cut**, **Low/High Shelf**, and **Parametric** [5-band]. These have all been supplanted with a new, better-sounding 7-band **Parametric EQ** model, and this will be automatically added in their place with your settings intact. In some cases, you may notice that the filtering might sound slightly different. This is due to improved peak filter Qs and more precise low and high cut slopes.
-
Volume leveling of parallel paths in Helix Stadium is slightly different, meaning that presets with parallel paths may sound slightly louder or softer than presets with serial paths. This can be easily compensated for from the Merge > Mixer or Output blocks’ Level parameter.
-
The relationship between the two sides of a dual Cab/IR block is slightly different, meaning that presets with dual cabs may sound slightly louder or softer than presets with a single cab/IR. This can be easily compensated for from the Cab blocks’ Level parameters.
-
In original Helix/HX, Snapshot Control is automatically enabled for any block parameter that includes a switch, pedal, or MIDI CC Controller Assignment. In Stadium, Snapshot Control is an independent, switchable option (with the “Snapshot Ctrl” switch available in the parameter’s Parameter Panel). When importing a Helix/HX preset into Stadium, all block parameters that include a Controller Assignment will automatically set the Snapshot Control switch to **On** to match the original behavior. Also, see [**Snapshots**](/en/helix-stadium/live/snapshots). [
https://youtu.be/Swp1_-xcIUM ](https://youtu.be/Swp1_-xcIUM)
1.
**Connect your Helix/HX device to your computer via USB and launch HX Edit.**
1.
**Export the desired file(s) from HX Edit:**
-
If you only have a few presets, it may be easier to simply drag them from HX Edit’s preset list onto your desktop or any window.*
-
To export an entire setlist, click **Export** at the top of the Librarian - Preset List, choose the destination folder, and click **Save**.
-
To export favorites, go to the Librarian - Favorites List, select the favorites you want, and drag them to your desktop or any window.
-
To export IRs, click the IR tab above the Preset List, select the IRs, and drag them to your desktop or any window.
[[panel-content]]
*******Tip:** Even easier, you can actually drag a preset from the HX Edit app’s preset library panel and drop it directly into the Helix Stadium app’s preset list to import it!
1.
**Connect Helix Stadium XL to your computer via Wi-Fi and launch the **[**Helix Stadium app**](/en/helix-stadium/live/helix-stadium-edit-application)**.**
1.
**Click the Librarian button ** <IMG 31950daa_App-LibrarianButton.png 37x35 alt='App Librarian Button'> ** at the top of the window. Import the Helix/HX files from step 2 into Helix Stadium:**
-
**Presets:** Click **Presets** in the left column and then **USER PRESETS** in the Preset List. Drag Helix/HX presets from your desktop into the list.
-
**Setlists:** Click **Presets** in the left column and then **USER PRESETS** in the Preset List. Click **Import**, browse to your Helix/HX setlist file, and click **Open**.
-
**Favorites:** Click **Favorites** in the left column. Drag Helix/HX favorites from your desktop into the librarian’s right pane.
-
**IRs:** Click **Cab IRs** in the left column. Drag individual IRs or folders of IRs into the list.
## [Selecting-Presets] Selecting Presets
Several methods exist for selecting presets:
### [Selecting-Presets-with-the-Upper-Knob] **Selecting Presets with the Upper Knob**
1.
**Turn the Upper Knob ** <IMG 4739e94a_Knob_Upper-Lower.png 50x53 alt='Upper knob'> ** to cue the desired preset within the current folder or setlist.*** The cued preset name appears below the header (see below).
1.
**Press the Upper Knob ** <IMG 4739e94a_Knob_Upper-Lower.png 50x53 alt='Upper knob'> ** to load it.**
-
To cancel a cued preset, **tap Cancel ** <IMG f496701c_CancelQueuedPreset.png 64x26 alt='CancelQueuedPreset.png'> **. **
[[panel-content]]
*******Note:** Turning the Upper Knob will skip over any “Empty” preset locations. <IMG 8befdd8e_QueuedPreset.png 640x400 alt='QueuedPreset.png'> Selecting a preset
### [Selecting-Presets-from-the-Preset-List] **Selecting Presets from the Preset List **
1.
**Tap the preset name in the header—or—press the Upper Knob ** <IMG 4739e94a_Knob_Upper-Lower.png 50x53 alt='Upper Knob'> **.** The Preset List appears. See [**The Preset List**](/en/helix-stadium/live/presets#preset-browser) section below.
1.
**In the left column, tap FACTORY PRESETS, USER PRESETS, or a setlist (if any).** Its presets appear in the list.
1.
**Swipe the list up and down (or turn the Upper Knob ** <IMG 4739e94a_Knob_Upper-Lower.png 50x53 alt='Upper Knob'> **) to find the preset you want and tap a preset to select it.** **Alternatively, double-tap a preset to select it and close the Preset List.**
### [Selecting-Presets-from-the-Switches] **Selecting Presets from the Switches**
1.
**Press FS6 (MODE) to enter Preset footswitch mode (see below).**
1.
**Press a preset switch to load it.**
1.
**In Preset mode, two banks of presets are visible at a time. To access more banks, press FS1 (Bank Up) or FS7 (Bank Down) one or more times to find the preset you want, then press the preset switch to load it.** See [**Footswitches**](/en/helix-stadium/live/top-panel-and-footswitches) for details. <IMG 34b3b88e_Switches_PresetMode.jpg 1292x368 alt='Preset footswitch mode - Helix Stadium XL'> Helix Stadium XL’s Preset footswitch mode <IMG 659c3baf_Stadium%20Preset%20FS%20Mode.png 640x400 alt='Stadium Preset FS Mode.png'> Helix Stadium Preset footswitch mode (Home > Play view)
### [Creating-a-New-Preset] Creating a **New Preset**
1.
**Tap Menu ** <IMG 9601a0a7_Button_MainMenu.png 53x45 alt='The main menu button'> ** in the upper left corner of the touchscreen and then tap New Preset ** <IMG 24489a80_Button_MenuNewPreset.png 143x111 alt="The main menu's New Preset button"> **.** The Select Template window appears (below left).
1.
**Tap the desired template from which you want to start your new preset.** If you’re not sure, tap “Empty Preset.”
1.
**Tap New Preset ** <IMG fbfa8426_image-20250401-205117.png 111x32 alt='The New Preset button'> **.** A new preset is created based on the template you chose (below right). <IMG 8c473c8d_SelectPresetTemplate.png 826x800 alt='SelectPresetTemplate.png'> The New Preset > Select Template window <IMG c7437536_EmptyNewPreset.png 640x400 alt='An empty New Preset'> An empty new preset
[[panel-content]]
**Tip: **Alternatively, from the Preset List, double-tap on an “Empty” preset location to load an empty new preset.
## [The-Preset-List] The Preset List
1.
**Tap the preset name in the header—or—press the Upper Knob ** <IMG 4739e94a_Knob_Upper-Lower.png 50x53 alt='Upper Knob'> **.** The Preset List appears: <IMG f5f99630_Stadium_PresetList.png 663x400 alt='Stadium_PresetList.png'> The Preset List screen
 <IMG 662ba5ae_01.png 34x33 alt='Item 01'> **Preset Number and Name: **The current preset’s index number and name are displayed at the top of the screen. Tap the name to open and close the Preset List.
 <IMG 00a638bc_02.png 34x33 alt='Item 2'> **Search Presets:** Tap <IMG c03f705c_PresetSearchField.png 374x56 alt='The Preset Search Field'> to type in the field and filter the list of presets. Type in a preset name, amp use, effect type used, or info text to filter the search results. See the following [**Searching Presets**](/en/helix-stadium/live/presets#search-presets) section.
 <IMG 7902605b_03.png 34x33 alt='Item 3'> **FACTORY PRESETS:** Tap <IMG d83b1cc1_FactoryPresetsFolder.png 346x47 alt='The Factory Presets Folder'> to show factory presets in the list.
 <IMG ace3959f_04.png 34x33 alt='Item 4'> **USER PRESETS:** Tap <IMG b8fbca68_UserPresetsFolder.png 269x51 alt='The User Presets Folder'> to show the 512 user preset locations in the list. Empty locations appear as “Empty.”
 <IMG 540cf86f_05.png 34x33 alt='Item 5'> **Setlists: **Tap a setlist to display its presets in the list. Setlist presets are indicated with an “alias” preset icon <IMG 31261fc9_AliasPresetIcon.png 46x44 alt='AliasPresetIcon.png'> , as they are not preset files themselves, but aliases of presets in the USER PRESETS folder.
 <IMG 051cce35_06.png 34x33 alt='Item 6'> **Preset List:** Tap once on a preset to select it. Double-tap a preset to select it and close the Preset List. / <IMG 467b1c7d_07.png 34x33 alt='Item 7'> **Sidebar:** Sidebar items are used to manage your setlists and presets. Note that different commands are available depending on the type of folder, setlist, or preset(s) selected.
-
**Manage Setlists:** Once you’ve created one or more setlists, tap to copy, move, reorder, and clear them. See [**Setlists**](/en/helix-stadium/live/presets#setlists)** **for details.
-
**New Setlist:** Tap to create and name a new empty setlist.
-
**Duplicate Setlist**: Tap to create and name a copy of the current setlist, including all its presets.
-
**Rename Setlist:** Tap to rename the current setlist.
-
**Manage Presets:** Tap to copy, move, reorder, or clear your presets. See [**Managing Presets**](/en/helix-stadium/live/presets#manage-presets) below.
-
**Rename Preset:** Tap to rename and color the current preset.
-
**MIDI Recall:** This read-only text displays the MIDI messages required to recall the current Setlist, Preset, and Snapshot.*
[[panel-content]]
*******Note:** Reordering setlists and presets will change the MIDI Recall CC and PC messages to which they respond. See [**MIDI**](/en/helix-stadium/live/midi).
### [Searching-Presets] Searching Presets
Instead of manually hunting through your preset lists, you can quickly perform a search to find what you’re looking for. See the following video for an overview, and the steps below. [
https://www.youtube.com/watch?v=nkIUcQzhrZc ](https://www.youtube.com/watch?v=nkIUcQzhrZc)
1.
**Tap the Search Presets field ** <IMG 966d7a3f_Button_SearchField.png 190x33 alt='The Search field'> ** and type in your search criteria.** Enter a preset name, amp or effect name (either what Line 6 calls them or the real product it’s based on), or Preset Info text that was added to the preset. For example, if you have three guitars—Yamaha, Guild, and Dunable—and you use Preset Info to type in which guitar was used, entering “Guild” into the Search Presets field will display all presets made for your Guild.
1.
**Tap the green Search button to dismiss the keyboard.** <IMG e48ec839_PresetSearch.png 640x400 alt='PresetSearch.png'> Searching presets
1.
**To cancel the search, tap the small X to the right of your search criteria.**
### [Managing-Presets] Managing Presets
1.
**Tap ** <IMG cbf8237e_Button_ManagePresets.png 208x43 alt="The sidebar's Manage Presets button"> ** in the sidebar.** Checkboxes appear to the left, and drag icons <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> appear to the right.
1.
**To reorder an item in the list, tap its drag icon ** <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> **and move it up or down. To reorder multiple items, tap their checkboxes to select them, then move them up and down as a group.** A blue line appears where the item(s) will be placed.
-
Reordering presets renumbers them accordingly and updates the MIDI PC values to which they respond.
1.
**To copy and paste one or more items to a different setlist, tap their checkboxes and drag them to the left and hover over the target setlist**; it automatically opens.** Continue dragging the preset(s) to the desired location in the target setlist.**
1.
Sidebar items are replaced with the following items (see screenshot below):
-
**Select All ** <IMG 46ce3649_ad9fa711-6755-42f5-b721-9b98251f3d6b 166x52 alt='SelectAll.png'> **: **Selects (checks) all items in the Preset List.
-
**Deselect All ** <IMG 381df4a3_ac371c99-1201-47f3-905b-94b3f440174b 188x52 alt='DeselectAll.png'> **:** Deselects (unchecks) all checked items in the Preset List.
-
**Delete Presets (USER PRESETS folder only):** **Permanently deletes all checked items from the USER PRESETS folder.** Note that this also deletes any aliases of these presets from any setlists.
-
**Clear Presets (setlists only):** Clears all checked presets from the selected setlist. Does not affect the original preset(s) in the USER PRESETS folder or any other setlist in which they may exist.
-
**Batch Color:** When multiple presets are checked, lets you change all presets' colors simultaneously.
-
**Create Setlist:** When one or more presets are checked, creates a new setlist with those presets. <IMG f3ef2714_Setlist_CheckedPresets.png 640x400 alt='Setlist_CheckedPresets.png'> Preset List > Manage Presets
1.
**When finished, tap Done ** <IMG cbb7acb0_e511ef13-a2b5-4457-a5f5-b58efc4a1526 174x50 alt='FavDoneButton.png'> **.**
1.
Once the desired presets are checked, use the following steps to perform the preset management tasks.
## [Setlists] Setlists
 <IMG aaecff3b_SetlistFolderIcon.png 41x45 alt='Setlist Folder Icon'> A **setlist** is simply a collection of presets. (Well, actually preset aliases <IMG 5c5bde4a_List_PresetAlias.png 58x43 alt="A setlist's alias preset icon."> . Read the important note at the top of this page.) Setlists let you easily curate lists of existing user presets and place them in any order. This can be helpful when you have different preset arrangements for your various live gigs, rehearsals, and/or studio sessions.
You can create up to 122 setlists, and each setlist can accommodate anywhere from 1 to 128 presets.
### [Creating-a-Setlist] Creating a Setlist
1.
From the Preset List, **tap New Setlist ** <IMG cb089db4_List_NewSetlist.png 69x17 alt="The Preset Browser's New Setlist button"> ** in the sidebar. **The keyboard appears. **Enter the name and tap Done ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='Done'> **. **The new setlist appears beneath the USER PRESETS folder.
1.
**Add presets to your new setlist by copying them from the USER PRESETS folder or any other setlist.** See [**Managing Presets**](/en/helix-stadium/live/presets#manage-presets).
### [Duplicating-a-Setlist] Duplicating a Setlist
1.
**From the Preset List, tap an existing setlist, then tap Duplicate Setlist ** <IMG d089d855_Button_DuplicateSetlist.png 211x46 alt='The Duplicate Setlist button.'> ** in the sidebar.** The keyboard appears. **Enter the name and tap Done ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='Done'> **. **The duplicated setlist appears in the left column.
### [Renaming-a-Setlist] Renaming a Setlist
1.
From the Preset List, tap an existing setlist, then tap Rename Setlist <IMG 07ffcaae_Button_RenameSetlist.png 102x25 alt='Rename Setlist '> in the sidebar. The keyboard appears. **Enter the new setlist’s name and tap Done ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='Done'> **.**
### [Managing-Setlists] Managing Setlists
1.
**Tap ** <IMG e48d8d52_Button_ManageSetlists.png 105x21 alt='Manage Setlists button'> ** in the sidebar.** Checkboxes appear to the left, and drag icons <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> appear to the right.
1.
**To reorder a setlist, tap its drag icon ** <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> **and move it up or down. To reorder multiple setlists, tap their checkboxes to select them, then move them up and down as a group.** A blue line appears where the setlist(s) will be placed.
1.
Sidebar items are replaced with the following items (see screenshot below):
-
**Select All ** <IMG 46ce3649_ad9fa711-6755-42f5-b721-9b98251f3d6b 166x52 alt='SelectAll.png'> **: **Selects (checks) all items in the Preset List.
-
**Deselect All ** <IMG 381df4a3_ac371c99-1201-47f3-905b-94b3f440174b 188x52 alt='DeselectAll.png'> **:** Deselects (unchecks) all checked items in the Preset List.
-
**Clear Presets:** Clears all checked setlists. Does not affect the original preset(s) in the USER PRESETS folder or any other setlist in which they may exist. <IMG 9816ac09_ManageSetlists.png 640x400 alt='The Manage Setlists screen'> Preset List > Manage Setlists
1.
**When finished, tap ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='The Done button'> **.**
[[panel-content]]
**Note:** The **FACTORY PRESETS** and **USER PRESETS** folders cannot be duplicated, renamed, or cleared.
[[panel-content]]
**Tip:** You can also use the [**Helix Stadium application**](/en/helix-stadium/live/librarian-view) to manage setlists and presets, including the ability to export them to your computer for use in the Helix Stadium Native plugin.
## [Templates] Templates [
https://youtu.be/zWxwl52Vqvs ](https://youtu.be/zWxwl52Vqvs)
 <IMG 748d93fa_Preset%20Template%20icon.png 39x42 alt='Preset Template icon'> Several preset **templates** are provided as a starting point every time you [**create a new preset**](/en/helix-stadium/live/presets#dc039ba0-865f-4b27-85d5-a7faa5346d43), and primarily deal with different routing scenarios, like parallel paths, 4-Cable Method, Super Serial (one massive path with 46 processing blocks), and more. Other than the “Empty Preset” template, you can overwrite all of these. You can also create and [**save your own templates**](/en/helix-stadium/live/saving-presets-preset-templates#saving-template)—with your most-used models, preferred signal routing, custom Command Center mapping, etc.—which is much faster and easier than recreating everything from scratch.
1.
**Tap the Main Menu icon ** <IMG 3db756a4_MainMenuButton.png 70x62 alt='The Main Menu button'> ** and then tap New Preset ** <IMG ed4dbed5_Menu_NewPreset.png 75x54 alt='New Preset Menu button'> **.** The Template List appears (see below). <IMG 8c473c8d_SelectPresetTemplate.png 826x800 alt='SelectPresetTemplate.png'> Template List
1.
Optional: To rename a template, **select the template and tap Rename Template ** <IMG a05bd203_RenameTemplate.png 244x55 alt='Rename Template command'> **in the sidebar.** The keyboard appears. **Enter the name and tap Done ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='Done'> **.** Note that “Empty Preset” cannot be renamed.
1.
Optional: To add a new template folder, **tap ** <IMG f98b1a97_Templates_NewFolder.png 191x44 alt='Add a New Folder command'> ** in the sidebar.** The keyboard appears. **Enter the name and tap Done ** <IMG d1ab2fbb_Button_Done.png 235x70 alt='Done'> **.**
1.
**Tap ** <IMG 76e953f4_ManageTemplatesButton.png 251x45 alt='ManageTemplatesButton.png'> ** in the sidebar.** Checkboxes appear to the left, and drag icons <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> appear to the right.
1.
**To reorder a template in the list, tap its drag icon ** <IMG 87e70f3c_DragIcon.png 46x47 alt="The preset's drag icon"> **and move it up or down. To reorder multiple templates, tap their checkboxes on to select them, then move them up and down as a group.** A blue line appears where the item(s) will be placed.
1.
Sidebar items are replaced with the following items (see screenshot below):
-
**Select All ** <IMG 46ce3649_ad9fa711-6755-42f5-b721-9b98251f3d6b 166x52 alt='SelectAll.png'> **: **Selects (checks) all items in the Templates List.
-
**Deselect All ** <IMG 381df4a3_ac371c99-1201-47f3-905b-94b3f440174b 188x52 alt='DeselectAll.png'> **:** Deselects (unchecks) all checked items in the Templates List.
-
**Move to Folder ** <IMG 2d33fbcd_4bf5b297-6fa0-4e9c-9423-3151125ccd6a 222x48 alt='Move To Folder button'> **:** Lets you move all selected items into a different folder (or out of a folder into the Templates root directory)
-
**Delete ** <IMG 97773be8_fcd3850d-7659-429b-b325-c7685fbb19ed 136x54 alt='DeleteFav.png'> **: ****Permanently deletes the selected templates and/or folders of templates.**
-
**When finished, tap Done ** <IMG 6f4b22df_a17a93b3-7eb7-423c-9095-fd74860a5a11 174x50 alt='FavDoneButton.png'> **.**
