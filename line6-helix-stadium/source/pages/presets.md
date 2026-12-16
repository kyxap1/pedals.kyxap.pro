# Presets, Setlists, and Templates
Please check out the video below for an overview of Presets, Setlists, and Preset Templates. Then, consult the sections on this page and the following sub-pages for additional details.
<https://youtu.be/dv2XdyJ8WxI>
**Looking for Presets?** Enter the Line 6 Green Room online community where you can find, audition, load, and share Stadium Presets, PROXY Clones, IRs, and more. Build your online Green Room library from within the Helix Stadium application's [**Green Room View**](https://manuals.line6.com/en/helix-stadium/VERSION/green-room-view.md).
![GreenRoom_Discover.png](GreenRoom_Discover.png)
Discover Stadium assets in the app's Green Room View
## About Presets
![Stadium_ListPreset.png](Stadium_ListPreset.png) A ***preset*** is capable of storing all signal flow blocks on the Home \> Edit screen and their settings/routings, all Snapshot assignments, all Bypass and Controller assignments, all Command Center assignments, any Preset Info notes, and which preset clip to play (if any). Essentially, a single preset can store a significant amount of data about how your tone sounds, feels, behaves, and is controlled.
![Factory Preset Folder Icon](FactoryPresetFolderIcon.png) Helix Stadium includes a number of presets in the **FACTORY PRESETS** folder to get you started.
**Important!** Presets in the FACTORY PRESETS folder *cannot* be overwritten or deleted by the user, and Line 6 reserves the right to expand, reorder, remove, and/or improve factory presets for future firmware updates. However, you *can* save any factory presets (heavily tweaked or otherwise) into the USER PRESETS folder. See [**Saving Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/saving-presets-preset-templates.md).
![User Preset Folder Icon](UserPresetFolderIcon.png) Helix Stadium has 512 empty preset locations in the **USER PRESETS** folder. This should be plenty of space to store your sonic madness, but if 512 isn't enough, note that you can save a virtually unlimited number of presets on your computer---or back them up to a microSD card (sold separately).
![Preset Template icon](Preset Template icon.png) Several preset ***templates*** are provided as a starting point every time you [**create a new preset**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#dc039ba0-865f-4b27-85d5-a7faa5346d43) and primarily deal with different routing scenarios, like parallel paths, 4-Cable Method, Super Serial (one massive path with 46 processing blocks), and more. Other than the "Empty Preset" template, you *can* overwrite all of these. You can also create and [**save your own preset templates**](https://manuals.line6.com/en/helix-stadium/VERSION/saving-presets-preset-templates.md#saving-template)---with your most used models, preferred signal routing, custom Command Center mapping, etc.---which is much faster and easier than recreating everything from scratch.
![Setlist Folder Icon](SetlistFolderIcon.png) A ***setlist*** is simply a collection of presets. (Well, actually preset *aliases* ![A setlist's alias preset icon.](List_PresetAlias.png) . Read the important note below.) Setlists let you easily curate lists of existing user presets and place them in any order. This can be helpful when you have different preset arrangements for your various live gigs, rehearsals, and/or studio sessions.
You can create up to 122 setlists, each accommodating 1 to 128 presets.
**Important!** Setlists only contain *aliases of* (or *pointers to* ) presets within the USER PRESETS folder; *they do not contain preset files themselves*. Therefore:
* If you rename or save changes to any preset, all presets with the same name---in *every* setlist plus the USER PRESETS folder---will also change.
* If you delete a preset from the USER PRESETS folder, all setlist presets (aliases) that reference it are cleared. If you clear a preset (alias) from a *setlist*, however, it is not deleted from the USER PRESETS folder or any other setlists.
* If you save a new preset directly to any setlist, it also automatically appears in the USER PRESETS folder.
If you think about it, this is a good thing, because if a preset exists across multiple setlists, you only have to tweak it once---all instances will be updated because they're really the same preset, just appearing in multiple locations. Just remember that if you want to save changes to a preset without messing with the others, **tap Save As from the Save screen and change the name** , just like you would with files on your computer. See [**Saving Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/saving-presets-preset-templates.md).
As a general guide, use the USER PRESETS folder to create your presets, and reserve setlists for placing those presets in a specific order for your performances, rehearsals, and recording sessions.
**Tip:** Use the [**Helix Stadium application**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md) to import, export, and manage presets (including preset templates, setlists, favorites, and Cab IRs), allowing you to create virtually unlimited libraries on your computer.
You can also export any "**Protected** " presets, clones, or IRs that you obtained from Green Room and loaded on your Helix Stadium device, allowing you to use them in your Helix Stadium Native plugin (v1.5 and later). Note that Protected Green Room assets are licensed to your Line 6 account, and can be used only on your authorized Helix Stadium device and Helix Stadium Native plugin. See the [**Green Room View**](https://manuals.line6.com/en/helix-stadium/VERSION/green-room-view.md) section.
## Importing Helix Stadium Native Plugin Presets
Presets saved in the Helix Stadium Native plugin are created as the same (.hsp) file type and are compatible with Helix Stadium devices, with no translations necessary. Likewise, Helix Stadium device presets can be loaded in the Helix Stadium Native plugin. Use the free Helix Stadium application's import and export features to share your presets between the plugin and device. Also, see the [***Helix Stadium Application Owner's Manual***](https://ygg-manuals.atlassian.net/wiki/display/line6/The+Librarian+View) for details on its Preset Librarian.
**Important! There are requirements for sharing presets between the Helix Stadium Native plugin and Helix Stadium devices:**
* Helix Stadium application version 1.3.3 (or later) and Helix Stadium device firmware v1.3.2 (or later) are required for preset compatibility.
* Presets obtained from Green Room and loaded to your Helix Stadium device can be exported to your computer via the Helix Stadium application (firmware and app version 1.5 or later). This allows them to be used in your authorized Helix Stadium Native plugin as well. Please see the [**Green Room View**](https://manuals.line6.com/en/helix-stadium/VERSION/green-room-view.md) section for details.
* Any Automation Assignments in a Helix Stadium Native preset are cleared when the preset is imported into Helix Stadium hardware since they are unsupported. (All Snapshot and MIDI CC Assignments are retained and are functional on the hardware.)
* The Helix Stadium Native plugin includes a feature to turn its "Hardware Compatibility Mode" **Off**. Presets created with the option disabled that exceed the hardware block and/or DSP limits (e.g., if the preset is saved with more than 2 Amp blocks per path) can only be used in the plugin, and cannot be imported by the Helix Stadium application. An error is displayed in the Helix Stadium app when attempting to import a preset that exceeds the hardware limits, as shown below.
![Error_HardwareCompatPreset.png](Error_HardwareCompatPreset.png)
Hardware Compatibility error
* All IRs, Clones, and Favorites are referenced independently by the Helix Stadium Native plugin. Therefore, all IR, Clone, and Favorite files need to be imported manually into the plugin's libraries. Please see the [***Helix Stadium Native Owner's Manual***](https://line6.com/support/manuals/helix-stadium-native).
* Helix Stadium hardware presets can also be used in the Helix Stadium Native plugin.
* The hardware's Send, Return, FX Loop, and Looper type blocks function only on Helix Stadium devices. Therefore, these block types will be unavailable in the preset when opened in the plugin (but are retained with the preset). All other blocks remain functional.
* All hardware switch, expression pedal, and trigger-type Controller Assignments are removed from the preset when the preset is loaded in the plugin.
* Stadium hardware presets can be exported directly from the Helix Stadium app into the Helix Stadium Native plugin's Presets folder, making them immediately available in its Preset Browser. By default, the plugin's Presets folder is in Documents \> Line 6 \> Helix Stadium Native \> Presets.
## Importing Helix/HX Presets
Helix Stadium can import presets and favorites from Helix Floor, Helix Rack, Helix LT, Helix Native, HX Effects, HX Stomp, and HX Stomp XL, as long as the hardware is running 3.50 or newer firmware or software when exporting them. There are some caveats, however; see the important yellow box below for preparing your Helix/HX assets.
**Important!** Before transferring your presets, setlists, favorites, and/or IRs from Helix/HX to Helix Stadium, there are several things to be aware of:
* Helix Stadium and the Helix Stadium application save and export all presets in a new (.hsp) preset file format, and model Favorites in a new (.hsf) file format. Therefore, any imported Helix/HX/Helix Native preset (.hlx) and Favorite (.fav) files are no longer "back-compatible" with the original device or software once exported from Helix Stadium. ***Please be sure to create and retain backups of your original presets to maintain compatibility with these earlier products, as covered in the Helix/HX and HX Edit Owner's Manuals, available at*** [**https://line6.com/support/manuals/**](https://line6.com/support/manuals/)***.***
* Your Helix/HX device (or Helix Native plugin) must be updated to 3.50 or higher *before* exporting presets or setlists. There's no guarantee that presets exported from earlier firmware will bring all the blocks forward. Note that some presets from the previous Line 6 CustomTone site may have been exported from earlier firmware and may not appear as intended. But if you load them into Helix/HX (running 3.50 or newer firmware) and then export, they should work fine.
* Helix Stadium can load individual presets, entire setlists, favorites, and IR (.wav) files from Helix/HX. It cannot load an entire Helix/HX backup file.
* The older Hybrid cab engine from Helix/HX is not included in Helix Stadium. Any Helix/HX presets with Hybrid cabs will automatically load an equivalent new cab, which will sound different.
* Helix/HX IR blocks are not fully restored upon import into Helix Stadium, due to its all-new, much more powerful file system. (The Cab block is set to the Cab IR subcategory, but no IR file is automatically loaded.) You will need to manually [**select an IR file**](https://manuals.line6.com/en/helix-stadium/VERSION/cab-blocks.md) from the Cab \> Cab IR List in Helix Stadium.
* Premium Helix, HX, and Helix Stadium premium presets (and IRs) you purchased from the previous **Line 6 Marketplace** site are supported and can be imported to your Helix Stadium device (firmware v1.5 and later). Marketplace assets can also be exported and will retain their license to your Line 6 account only.
* 1024-sample IRs from Helix/HX are converted to 2048-sample.
* Helix Stadium does not include four EQ types from Helix/HX: **Simple EQ** , **Low and High Cut** , **Low/High Shelf** , and **Parametric** \[5-band\]. These have all been supplanted with a new, better-sounding 7-band **Parametric EQ** model, and this will be automatically added in their place with your settings intact. In some cases, you may notice that the filtering might sound slightly different. This is due to improved peak filter Qs and more precise low and high cut slopes.
* Volume leveling of parallel paths in Helix Stadium is slightly different, meaning that presets with parallel paths may sound slightly louder or softer than presets with serial paths. This can be easily compensated for from the Merge \> Mixer or Output blocks' Level parameter.
* The relationship between the two sides of a dual Cab/IR block is slightly different, meaning that presets with dual cabs may sound slightly louder or softer than presets with a single cab/IR. This can be easily compensated for from the Cab blocks' Level parameters.
* In original Helix/HX, Snapshot Control is automatically enabled for any block parameter that includes a switch, pedal, or MIDI CC Controller Assignment. In Stadium, Snapshot Control is an independent, switchable option (with the "Snapshot Ctrl" switch available in the parameter's Parameter Panel). When importing a Helix/HX preset into Stadium, all block parameters that include a Controller Assignment will automatically set the Snapshot Control switch to **On** to match the original behavior. Also, see [**Snapshots**](https://manuals.line6.com/en/helix-stadium/VERSION/snapshots.md).
<https://youtu.be/Swp1_-xcIUM>
1. **Connect your Helix/HX device to your computer via USB and launch HX Edit.**
2. **Export the desired file(s) from HX Edit:**
* If you only have a few presets, it may be easier to simply drag them from HX Edit's preset list onto your desktop or any window.^\*^
* To export an entire setlist, click **Export** at the top of the Librarian - Preset List, choose the destination folder, and click **Save**.
* To export favorites, go to the Librarian - Favorites List, select the favorites you want, and drag them to your desktop or any window.
* To export IRs, click the IR tab above the Preset List, select the IRs, and drag them to your desktop or any window.
^**\***^**Tip:** Even easier, you can actually drag a preset from the HX Edit app's preset library panel and drop it directly into the Helix Stadium app's preset list to import it!
3. **Connect Helix Stadium XL to your computer via Wi-Fi and launch the** [**Helix Stadium app**](https://manuals.line6.com/en/helix-stadium/VERSION/helix-stadium-edit-application.md)**.**
4. **Click the Librarian button** ![App Librarian Button](App-LibrarianButton.png) **at the top of the window. Import the Helix/HX files from step 2 into Helix Stadium:**
* **Presets:** Click **Presets** in the left column and then **USER PRESETS** in the Preset List. Drag Helix/HX presets from your desktop into the list.
* **Setlists:** Click **Presets** in the left column and then **USER PRESETS** in the Preset List. Click **Import** , browse to your Helix/HX setlist file, and click **Open**.
* **Favorites:** Click **Favorites** in the left column. Drag Helix/HX favorites from your desktop into the librarian's right pane.
* **IRs:** Click **Cab IRs** in the left column. Drag individual IRs or folders of IRs into the list.
## Selecting Presets
Several methods exist for selecting presets:
### **Selecting Presets with the Upper Knob**
1. **Turn the Upper Knob** ![Upper knob](Knob_Upper-Lower.png) **to cue the desired preset within the current folder or setlist.** ^\*^The cued preset name appears below the header (see below).
2. **Press the Upper Knob** ![Upper knob](Knob_Upper-Lower.png) **to load it.**
* To cancel a cued preset, **tap Cancel** ![CancelQueuedPreset.png](CancelQueuedPreset.png) **.**
^**\***^**Note:** Turning the Upper Knob will skip over any "Empty" preset locations.
![QueuedPreset.png](QueuedPreset.png)
Selecting a preset
### **Selecting Presets from the Preset List**
1. **Tap the preset name in the header---or---press the Upper Knob** ![Upper Knob](Knob_Upper-Lower.png) **.** The Preset List appears. See [**The Preset List**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#preset-browser) section below.
2. **In the left column, tap FACTORY PRESETS, USER PRESETS, or a setlist (if any).** Its presets appear in the list.
3. **Swipe the list up and down (or turn the Upper Knob** ![Upper Knob](Knob_Upper-Lower.png) **) to find the preset you want and tap a preset to select it.** **Alternatively, double-tap a preset to select it and close the Preset List.**
### **Selecting Presets from the Switches**
1. **Press FS6 (MODE) to enter Preset footswitch mode (see below).**
2. **Press a preset switch to load it.**
3. **In Preset mode, two banks of presets are visible at a time. To access more banks, press FS1 (Bank Up) or FS7 (Bank Down) one or more times to find the preset you want, then press the preset switch to load it.** See [**Footswitches**](https://manuals.line6.com/en/helix-stadium/VERSION/top-panel-and-footswitches.md) for details.
![Preset footswitch mode - Helix Stadium XL](Switches_PresetMode.jpg)
Helix Stadium XL's Preset footswitch mode
![Stadium Preset FS Mode.png](Stadium Preset FS Mode.png)
Helix Stadium Preset footswitch mode (Home \> Play view)
### Creating a **New Preset**
1. **Tap Menu** ![The main menu button](Button_MainMenu.png) **in the upper left corner of the touchscreen and then tap New Preset** ![The main menu's New Preset button](Button_MenuNewPreset.png) **.** The Select Template window appears (below left).
2. **Tap the desired template from which you want to start your new preset.** If you're not sure, tap "Empty Preset."
3. **Tap New Preset** ![The New Preset button](image-20250401-205117.png) **.** A new preset is created based on the template you chose (below right).
![SelectPresetTemplate.png](SelectPresetTemplate.png)
The New Preset \> Select Template window
![An empty New Preset](EmptyNewPreset.png)
An empty new preset
**Tip:**Alternatively, from the Preset List, double-tap on an "Empty" preset location to load an empty new preset.
## The Preset List
1. **Tap the preset name in the header---or---press the Upper Knob** ![Upper Knob](Knob_Upper-Lower.png) **.** The Preset List appears:
![Stadium_PresetList.png](Stadium_PresetList.png)
The Preset List screen
![Item 01](01.png) **Preset Number and Name:**The current preset's index number and name are displayed at the top of the screen. Tap the name to open and close the Preset List.
![Item 2](02.png) **Search Presets:** Tap ![The Preset Search Field](PresetSearchField.png) to type in the field and filter the list of presets. Type in a preset name, amp use, effect type used, or info text to filter the search results. See the following [**Searching Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#search-presets) section.
![Item 3](03.png) **FACTORY PRESETS:** Tap ![The Factory Presets Folder](FactoryPresetsFolder.png) to show factory presets in the list.
![Item 4](04.png) **USER PRESETS:** Tap ![The User Presets Folder](UserPresetsFolder.png) to show the 512 user preset locations in the list. Empty locations appear as "Empty."
![Item 5](05.png) **Setlists:** Tap a setlist to display its presets in the list. Setlist presets are indicated with an "alias" preset icon ![AliasPresetIcon.png](AliasPresetIcon.png) , as they are not preset files themselves, but aliases of presets in the USER PRESETS folder.
![Item 6](06.png) **Preset List:** Tap once on a preset to select it. Double-tap a preset to select it *and* close the Preset List.
![Item 7](07.png) **Sidebar:** Sidebar items are used to manage your setlists and presets. Note that different commands are available depending on the type of folder, setlist, or preset(s) selected.
* **Manage Setlists:** Once you've created one or more setlists, tap to copy, move, reorder, and clear them. See [**Setlists**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#setlists)for details.
* **New Setlist:** Tap to create and name a new empty setlist.
* **Duplicate Setlist**: Tap to create and name a copy of the current setlist, including all its presets.
* **Rename Setlist:** Tap to rename the current setlist.
* **Manage Presets:** Tap to copy, move, reorder, or clear your presets. See [**Managing Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#manage-presets) below.
* **Rename Preset:** Tap to rename and color the current preset.
* **MIDI Recall:** This read-only text displays the MIDI messages required to recall the current Setlist, Preset, and Snapshot.^\*^
^**\***^**Note:** Reordering setlists and presets will change the MIDI Recall CC and PC messages to which they respond. See [**MIDI**](https://manuals.line6.com/en/helix-stadium/VERSION/midi.md).
### Searching Presets
Instead of manually hunting through your preset lists, you can quickly perform a search to find what you're looking for. See the following video for an overview, and the steps below.
<https://www.youtube.com/watch?v=nkIUcQzhrZc>
1. **Tap the Search Presets field** ![The Search field](Button_SearchField.png) **and type in your search criteria.** Enter a preset name, amp or effect name (either what Line 6 calls them or the real product it's based on), or Preset Info text that was added to the preset. For example, if you have three guitars---Yamaha, Guild, and Dunable---and you use Preset Info to type in which guitar was used, entering "Guild" into the Search Presets field will display all presets made for your Guild.
2. **Tap the green Search button to dismiss the keyboard.**
![PresetSearch.png](PresetSearch.png)
Searching presets
3. **To cancel the search, tap the small X to the right of your search criteria.**
### Managing Presets
1. **Tap** ![The sidebar's Manage Presets button](Button_ManagePresets.png) **in the sidebar.** Checkboxes appear to the left, and drag icons ![The preset's drag icon](DragIcon.png) appear to the right.
2. **To reorder an item in the list, tap its drag icon** ![The preset's drag icon](DragIcon.png) **and move it up or down. To reorder multiple items, tap their checkboxes to select them, then move them up and down as a group.** A blue line appears where the item(s) will be placed.
* Reordering presets renumbers them accordingly and updates the MIDI PC values to which they respond.
3. **To copy and paste one or more items to a different setlist, tap their checkboxes and drag them to the left and hover over the target setlist** ; it automatically opens.**Continue dragging the preset(s) to the desired location in the target setlist.**
4. Sidebar items are replaced with the following items (see screenshot below):
* **Select All** ![SelectAll.png](ad9fa711-6755-42f5-b721-9b98251f3d6b) **:**Selects (checks) all items in the Preset List.
* **Deselect All** ![DeselectAll.png](ac371c99-1201-47f3-905b-94b3f440174b) **:** Deselects (unchecks) all checked items in the Preset List.
* **Delete Presets (USER PRESETS folder only):** ***Permanently deletes all checked items from the USER PRESETS folder.*** Note that this also deletes any aliases of these presets from any setlists.
* **Clear Presets (setlists only):** Clears all checked presets from the selected setlist. Does not affect the original preset(s) in the USER PRESETS folder or any other setlist in which they may exist.
* **Batch Color:** When multiple presets are checked, lets you change all presets' colors simultaneously.
* **Create Setlist:** When one or more presets are checked, creates a new setlist with those presets.
![Setlist_CheckedPresets.png](Setlist_CheckedPresets.png)
Preset List \> Manage Presets
5. **When finished, tap Done** ![FavDoneButton.png](e511ef13-a2b5-4457-a5f5-b58efc4a1526) **.**
6. Once the desired presets are checked, use the following steps to perform the preset management tasks.
## Setlists
![Setlist Folder Icon](SetlistFolderIcon.png) A ***setlist*** is simply a collection of presets. (Well, actually preset *aliases* ![A setlist's alias preset icon.](List_PresetAlias.png) . Read the important note at the top of this page.) Setlists let you easily curate lists of existing user presets and place them in any order. This can be helpful when you have different preset arrangements for your various live gigs, rehearsals, and/or studio sessions.
You can create up to 122 setlists, and each setlist can accommodate anywhere from 1 to 128 presets.
### Creating a Setlist
1. From the Preset List, **tap New Setlist** ![The Preset Browser's New Setlist button](List_NewSetlist.png) **in the sidebar.** The keyboard appears. **Enter the name and tap Done** ![Done](Button_Done.png) **.**The new setlist appears beneath the USER PRESETS folder.
2. **Add presets to your new setlist by copying them from the USER PRESETS folder or any other setlist.** See [**Managing Presets**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#manage-presets).
### Duplicating a Setlist
1. **From the Preset List, tap an existing setlist, then tap Duplicate Setlist** ![The Duplicate Setlist button.](Button_DuplicateSetlist.png) **in the sidebar.** The keyboard appears. **Enter the name and tap Done** ![Done](Button_Done.png) **.**The duplicated setlist appears in the left column.
### Renaming a Setlist
1. From the Preset List, tap an existing setlist, then tap Rename Setlist ![Rename Setlist](Button_RenameSetlist.png) in the sidebar. The keyboard appears. **Enter the new setlist's name and tap Done** ![Done](Button_Done.png) **.**
### Managing Setlists
1. **Tap** ![Manage Setlists button](Button_ManageSetlists.png) **in the sidebar.** Checkboxes appear to the left, and drag icons ![The preset's drag icon](DragIcon.png) appear to the right.
2. **To reorder a setlist, tap its drag icon** ![The preset's drag icon](DragIcon.png) **and move it up or down. To reorder multiple setlists, tap their checkboxes to select them, then move them up and down as a group.** A blue line appears where the setlist(s) will be placed.
3. Sidebar items are replaced with the following items (see screenshot below):
* **Select All** ![SelectAll.png](ad9fa711-6755-42f5-b721-9b98251f3d6b) **:**Selects (checks) all items in the Preset List.
* **Deselect All** ![DeselectAll.png](ac371c99-1201-47f3-905b-94b3f440174b) **:** Deselects (unchecks) all checked items in the Preset List.
* **Clear Presets:** Clears all checked setlists. Does not affect the original preset(s) in the USER PRESETS folder or any other setlist in which they may exist.
![The Manage Setlists screen](ManageSetlists.png)
Preset List \> Manage Setlists
4. **When finished, tap** ![The Done button](Button_Done.png) **.**
**Note:** The **FACTORY PRESETS** and **USER PRESETS** folders cannot be duplicated, renamed, or cleared.
**Tip:** You can also use the [**Helix Stadium application**](https://manuals.line6.com/en/helix-stadium/VERSION/librarian-view.md) to manage setlists and presets, including the ability to export them to your computer for use in the Helix Stadium Native plugin.
## Templates
<https://youtu.be/zWxwl52Vqvs>
![Preset Template icon](Preset Template icon.png) Several preset ***templates*** are provided as a starting point every time you [**create a new preset**](https://manuals.line6.com/en/helix-stadium/VERSION/presets.md#dc039ba0-865f-4b27-85d5-a7faa5346d43), and primarily deal with different routing scenarios, like parallel paths, 4-Cable Method, Super Serial (one massive path with 46 processing blocks), and more. Other than the "Empty Preset" template, you *can* overwrite all of these. You can also create and [**save your own templates**](https://manuals.line6.com/en/helix-stadium/VERSION/saving-presets-preset-templates.md#saving-template)---with your most-used models, preferred signal routing, custom Command Center mapping, etc.---which is much faster and easier than recreating everything from scratch.
1. **Tap the Main Menu icon** ![The Main Menu button](MainMenuButton.png) **and then tap New Preset** ![New Preset Menu button](Menu_NewPreset.png) **.** The Template List appears (see below).
![SelectPresetTemplate.png](SelectPresetTemplate.png)
Template List
2. Optional: To rename a template, **select the template and tap Rename Template** ![Rename Template command](RenameTemplate.png) **in the sidebar.** The keyboard appears. **Enter the name and tap Done** ![Done](Button_Done.png) **.** Note that "Empty Preset" cannot be renamed.
3. Optional: To add a new template folder, **tap** ![Add a New Folder command](Templates_NewFolder.png) **in the sidebar.** The keyboard appears. **Enter the name and tap Done** ![Done](Button_Done.png) **.**
4. **Tap** ![ManageTemplatesButton.png](ManageTemplatesButton.png) **in the sidebar.** Checkboxes appear to the left, and drag icons ![The preset's drag icon](DragIcon.png) appear to the right.
5. **To reorder a template in the list, tap its drag icon** ![The preset's drag icon](DragIcon.png) **and move it up or down. To reorder multiple templates, tap their checkboxes on to select them, then move them up and down as a group.** A blue line appears where the item(s) will be placed.
6. Sidebar items are replaced with the following items (see screenshot below):
* **Select All** ![SelectAll.png](ad9fa711-6755-42f5-b721-9b98251f3d6b) **:**Selects (checks) all items in the Templates List.
* **Deselect All** ![DeselectAll.png](ac371c99-1201-47f3-905b-94b3f440174b) **:** Deselects (unchecks) all checked items in the Templates List.
* **Move to Folder** ![Move To Folder button](4bf5b297-6fa0-4e9c-9423-3151125ccd6a) **:** Lets you move all selected items into a different folder (or out of a folder into the Templates root directory)
* **Delete** ![DeleteFav.png](fcd3850d-7659-429b-b325-c7685fbb19ed) **:** ***Permanently deletes the selected templates and/or folders of templates.***
7. **When finished, tap Done** ![FavDoneButton.png](a17a93b3-7eb7-423c-9095-fd74860a5a11) **.**
