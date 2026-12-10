 Breadcrumbs
# [] Selecting and Managing Clones
Clones are stored as files within Helix Stadium’s internal memory. Like IR files, clone files can be selected, auditioned, and managed from their own browser via the Model List, as covered in the sections below.
## [Selecting-Clones] Selecting Clones
The steps for selecting a clone file for your preset are similar to selecting a Cab IR file via the Model List, as described below.
1.
In the Home > Edit screen of your preset, tap on an empty block location in the signal flow and choose the category type in the Inspector for the desired clone:
-
For an **Amp** or **Amp+Cab** type clone, tap the <IMG edab55b7_Button_Amp.png 140x100 alt='Amp category button'> **Amp** category button.*
-
For a **Preamp** type clone, tap the <IMG 47f8a541_Button_Preamp.png 140x100 alt='Preamp category button'> **Preamp** category button.
-
For a **Distortion** type clone, tap the <IMG bf1e7563_Button_Distortion.png 140x100 alt='Distortion category button'> **Distortion** category button.
[[panel-content]]
*******Tip:** When adding an Amp type clone to your preset, you’ll likely want to manually add a Cab block after it within the path. Unlike with Amp models, when the Amp clone type is selected, the **Add Cab Block** sidebar option is not available (since we can’t magically determine an optimal “matched” Cab model for your Amp clone).
Then tap <IMG 7b8980cb_CLONES%20Sidebar%20Selector.png 70x23 alt='The CLONES Sidebar Selector'> in the right sidebar of the Model list to select the category’s clone type. <IMG aed38966_ModelList_AmpClone.png 640x400 alt='ModelList_AmpClone.png'> An Amp type clone is selected <IMG 4f10a1d3_ModelList_Amp-CabClone.png 640x400 alt='ModelList_Amp-CabClone.png'> An Amp+Cab type clone is selected <IMG eb4b6f1e_ModelList_PreampClone.png 640x400 alt='ModelList_PreampClone.png'> A Preamp type clone is selected <IMG 653abe0e_ModelList_DistClone.png 640x400 alt='ModelList_DistClone.png'> A Distortion type clone is selected
1.
Once you’ve selected the clone type, tap in the “<EMPTY>” Clone selector box <IMG 7544ecd5_Clone%20Empty.png 253x29 alt='The Empty Clone file box'> at the top of the Inspector to open the clone type’s file browser. <IMG 4a271b0b_Amp%20Clones%20File%20Browser.png 640x400 alt='Amp Clones File Browser.png'> The Clone File Browser (Amp type clones list)
1.
All USER CLONES you’ve imported or created for the selected Clone type are listed alphabetically in the right column.
-
Any folders you’ve created appear at the top of the right column (see the New Folder below).
1.
**Tap any clone file once to load and audition it, while keeping its list open for further browsing.** Or, tap a clone file twice to load it and return to the Home - Edit screen. The clone’s parameters appear in the Inspector, which you can adjust while auditioning. See **Clone Parameters** below.
1.
**Tap the top header of the Inspector to return to the Home View.** You can now edit, move, and create controller and snapshot assignments for the clone, much like any block.
1.
**To clear the clone file from the clone block,** tap the small **X** icon at the right of the Clone Selector box <IMG 71f149a9_Remove%20Clone%20button.png 397x72 alt='The Remove Clone button'> . The box then appears “<EMPTY>.” An empty clone block applies no processing to the signal.
1.
**Tap ** <IMG 46373e5a_Manage%20Clones%20command.png 210x48 alt='Manage Files sidebar button'> to move clones between folders or delete them. See the next section.
1.
**Tap ** <IMG 2303e8cd_Rename%20Files%20button.png 214x52 alt='Rename File button'> to rename the selected clone file or selected folder.
1.
**Tap ** <IMG 4f85a46b_New%20Folder%20button.png 187x41 alt='New Folder sidebar button'> to add a subfolder within the current clone type folder, and type in the desired name. Adding folders can be helpful to manage large lists of clones (e.g., Clean, Dirty, Face Melting, etc.) See the following **Managing Clones** section for moving clones.
[[panel-content]]
**Note:** A maximum of 2,048 Clone files can be stored on a Helix Stadium device. If you import several hundred Clone files or more in one session, the next time you power on Helix Stadium, it may take a few extra minutes to complete initial indexing for the Clone Library. Subsequent startups will not require this additional indexing time. Remember that you can use the Helix Stadium app to Export Clone files to your computer to store them there, and delete them from Stadium if you’re accumulating too many on the device.
## [Managing-Clone-Files] Managing Clone Files
Tap <IMG 46373e5a_Manage%20Clones%20command.png 210x48 alt='Manage Clones command'> to show sidebar options to select, move clones into folders, or delete clones & folders. Check the box to select one or more clones to apply the sidebar commands. <IMG a6a79783_Amp%20Clones%20Manage%20Clones.png 640x400 alt='Amp Clones Manage Clones.png'> The Clone File Browser > Managing Files screen
-
 <IMG 6b529372_Sidebar_SelectAll.png 85x27 alt='Select All sidebar button'> **Select All**: “Checks” all clone files in the list.
-
 <IMG 518fb891_DeselectAll.png 94x26 alt='Deselect All sidebar button'> **Deselect All**: “Unchecks” all checked clone files in the list.
-
 <IMG 95bf2a38_MoveToFolderButton.png 119x24 alt='Move To Folder sidebar button'> **Move to Folder**: Select one or more clones, then click to open the Move to Folder dialog to select a destination folder to move them, as shown below. (Note that a Folder can also be selected to move it with all its contents into another folder.) <IMG d9cc1987_Move-to-Folder-dialog.jpg 640x400 alt='Move-to-Folder-dialog.jpg'> The Move to Folder dialog
-
 <IMG a4070410_DeleteFav.png 68x27 alt='Delete sidebar button'> **Delete**: Permanently clears the selected clones and folders from Helix Stadium.† **Note that deleting a folder also permanently deletes all Clone files within the folder. There is no Undo for deleting Clone files or folders. **
[[panel-content]]
**†****Note: **Deleting a clone file from the Clone Library that is used within any saved preset will result in the preset’s respective Amp/Preamp/Distortion block changing to “unknown” <IMG 9c2c30e7_Missing%20Clone.png 340x27 alt='Missing Clone indicator'> with no clone file loaded in its tab. Tap the “unknown” tab and choose a different clone file from the browser (or replace the clone file with an amp/preamp/distortion model), then save the preset to retain your change.
It’s a great idea to perform a backup before you start deleting your clones—all your user clones are included when [**Creating a Backup**](/en/helix-stadium/live/helix-stadium-maintenance#83a5eda2-2a1b-4e1e-8759-96f624524c69) to your microSD card (microSD cards are sold separately). You can also use the Helix Stadium application’s [**Clones Librarian**](/en/helix-stadium/live/librarian-view#e6b293b7-cb03-492c-836c-873e48e4c657) to export clone files and create an unlimited library on your computer for backup and sharing.
[[panel-content]]
**Tip:** You can also use the [**Helix Stadium app’s Librarian View**](/en/helix-stadium/live/librarian-view) to manage your clones, as well as export and import them to/from your computer.
## [Clone-Parameters] Clone Parameters
Once a clone file is selected for a Clone block, its parameters are available within the Inspector. All clone types offer the same set of parameters, with all set “flat” as the initial default, as described below. <IMG b85b2a21_Clone%20Parameters%20-%20Amp.png 640x92 alt='Clone Parameters - Amp.png'> Clone block parameters
[[panel-content]]
**Tip: **These clone parameters are also available for previewing within the clone creation Compare screen. Please see the [**Compare step**](/en/helix-stadium/live/clones#clone-compare) on the previous Clones page.
| |
**Parameter** |
**Description**
| |
**Pre Gain** |
Adjusts the amount of gain fed into the clone. Reduce the level for cleaner tones, or increase to drive the amp/preamp/distortion clone for increased saturation and distortion.
| |
**Low Cut** |
A High Pass Filter to reduce the level of all frequencies below the selected cutoff value.
| |
**Low**
**Mid**
**High** |
Adjusts the bass, midrange, and treble, respectively.
| |
**High Cut** |
A Low Pass Filter to reduce the level of all frequencies above the selected cutoff value.
| |
**Post Gain** |
Adjusts the output level. Use this to adjust the clone's overall level without affecting its tone.
### [Parameter-Panel] Parameter Panel
Just as with Amp, Cab, and Effect parameters, tap on any Inspector Clone parameter to open its Parameter Panel, where you can use its large slider for adjustment, assign a controller, or enable snapshot control. Please see the [**Creating and Editing Tones > Parameter Panel**](/en/helix-stadium/live/building-and-editing-tones#a40a6151-8ad3-457a-a0bc-e65f4bc8aa32) section for additional details. <IMG 38e2e7b7_Clone%20Parameter%20Panel.png 640x400 alt='Clone Parameter Panel.png'> Parameter Panel for an Amp Clone’s parameter
 /
