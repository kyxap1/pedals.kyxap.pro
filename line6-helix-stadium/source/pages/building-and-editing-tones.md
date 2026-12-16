# Creating and Editing Tones
Please check out the following video for an overview of creating and editing your own tones on Helix Stadium. Then consult this page for step-by-step instructions and helpful tips.
<https://youtu.be/_zwCpyXUiRc>
**Tip:** A great way to start using Helix Stadium is to try out the selection of Factory Presets and get familiar with the tonal possibilities. Or, launch the Helix Stadium app and visit [**Green Room**](https://manuals.line6.com/en/helix-stadium/VERSION/green-room-view.md) to grab some other Stadium users' creations. Soon enough, you'll certainly want to start creating your own tone masterpieces. This page covers the steps for putting together and editing tones to start building your own collection of presets.
**Be sure to start with your Stadium's Phones and Output volume set to a minimum, and gradually raise the volume as you add blocks to your tone.**
## Creating a **New Preset**
1. **Tap Menu** ![The main menu button](Button_MainMenu.png) **in the upper left corner of the touchscreen and then tap New Preset** ![The main menu's New Preset button](Button_MenuNewPreset.png) **.** The Select Template window appears (below left).
2. **Tap the desired template from which you want to start your new preset.** If you're not sure, tap "Empty Preset."
3. **Tap New Preset** ![The New Preset button](image-20250401-205117.png) **.** A new preset is created based on the template you chose (below right).
![SelectPresetTemplate.png](SelectPresetTemplate.png)
The New Preset \> Select Template window
![An empty New Preset](EmptyNewPreset.png)
An empty new preset
**Tip:**Alternatively, from the Preset List, double-tap on an "Empty" preset location to load an empty new preset.
## Adding Blocks
### ![Item 01](01.png) **Add an Amp and Cab**
1. **From the Home screen, tap an empty location on Path 1A.** Block categories appear in the inspector:
![Inspector_Amp-PreampCategoryButtons.png](Inspector_Amp-PreampCategoryButtons.png)
Quick block selector (None block selected on the Home \> Edit screen)
2. **Tap the Amp or Preamp button and double-tap on an Amp from the** [**Model List**](https://manuals.line6.com/en/helix-stadium/VERSION/the-model-browser.md)**.** By default, the selected Amp and a matching Cab block are added---see [**Cabs and Cab IRs**](https://manuals.line6.com/en/helix-stadium/VERSION/cab-blocks.md) for details. You'll see your blocks in the Home View - Edit screen.
![The Model Browser showing the Amp - Guitar Amp model list](AmpModelList.png)
Selecting an Amp from the Model List
![An amp and cab block are added to the New Preset](Amp-CabBlocksAdded.png)
An Amp \& matching Cab are added to the preset
### ![Item 2](02.png) **Add Some Effects**
1. **Following the procedure from step** ![Item 01](01.png) **, use the Model List to add some effects blocks.**There are a few general guidelines for effects placement, but also feel free to totally ignore them and experiment.
* Add Pitch/Synth, Wah/Filter, Dynamics, and Distortion blocks before the Amp and Cab (in what we call "Pre" position). It's best to use mono models in the Pre position since Amp blocks are mono and will sum any incoming stereo signal.
* Add Modulation, Delay, and Reverb blocks after the Amp and Cab ("Post" position), especially when using distorted amp settings, for a smoother overall sound. (Quite a few Modulation models sound different, but equally great, in the "Pre" position too.)
* A Looper is usually preferred as the last block before the Output block, so your loop recordings can capture your full amp + effects signal. Use a stereo Looper type if you want your loop recordings to capture stereo effects.
* An EQ can be useful in many different positions in the tone; multiple EQ blocks can even be used to shape the sound and level feeding into an amp, before or after specific effects, etc.
**Tip: Quickly change an existing block between mono and stereo versions.**Say you have a mono Cosmos Echo with your settings all tweaked, but now want to change it to a stereo Cosmos Echo without losing your parameter settings...
1. Tap to select the Delay block.
2. Tap the mono symbol to the right of the Cosmos Delay model name in the Inspector.
3. Tap **Yes, Switch** to convert to stereo.
![Swap mono to stereo.png](Swap mono to stereo.png)
Quickly changing a mono effect to stereo
The stereo version of the model is now loaded with all your applicable parameter values retained! You can do the same to change a stereo effect block to mono.
**Note:** Existing Controller and Snapshot assignments are not retained when changing the mono/stereo version of the model.
This function is not available for Legacy, Clone, or other effects that are offered only in mono or only in stereo format.
Congratulations! You have now built a robust tone that you can start tweaking as desired... or just dive in and start playing.
![An example of a full, single path tone](MyGuitarTone.png)
A full, single path tone
## Selecting Blocks and Adjusting Parameters
### ![Item 01](01.png) **Select a Block**
From the Home \> Edit screen, **tap a block to select it.** **Alternatively, touch any assigned Stomp switch to instantly jump to its assigned item, or touch repeatedly to cycle through multiple items assigned to the switch.** Selected blocks have a thicker white outline, and their parameters appear in the inspector below.
![A reverb block is selected showing its parameters in the Inspector](ReverbSelected.png)
A Reverb block is selected, and its parameters are shown in the Inspector
**Note:** The Inspector shows up to eight parameters at a time for the selected block. Many blocks include more than eight parameters, which are available on additional "pages" in the Inspector, as indicated by the line shown just above the parameters in the Inspector. Swipe the Inspector left/right to access additional parameter pages.
### ![Item 2](02.png) **Adjust a Block's Parameters**
There are a few ways to adjust parameters:
#### Use the Focus View
For any Amp, Preamp, or Effect model, tap the Focus View button ![FocusViewButton_Reverb.png](FocusViewButton_Reverb.png) at the top left of the Inspector to open the Focus View screen---see [**The Focus View**](https://manuals.line6.com/en/helix-stadium/VERSION/the-focus-view.md) section for details.
![A reverb block is selected showing its parameters in the Inspector](FocusView_NonLnearReverb.png)
Editing a Reverb model using the Focus View
#### Use the Inspector Parameters
Turn the Knob 1\~8 below the Main Display that corresponds to the Inspector parameter shown directly above it to adjust its value.
![Knobs 1 through appear below the Inspector's eight visible parameters](EditKnobs.png)
Knobs 1\~8 can be used to adjust each of the 8 parameters displayed within the Inspector
#### Use the Parameter Panel
Tap once directly on a parameter in the Inspector to open the **Parameter Panel** . Here, you can read details about the parameter, and adjust its value by tapping and dragging the slider. Optionally, for numerical values, tap on the value in the panel, enter a precise value, and tap **Done**.
![The Parameter Panel](ParameterPanel.png)
The pop-up Parameter Panel (Reverb - Mix parameter selected)
![Editing a numerical parameter value](NumericParameterValue.png)
Editing a numerical value
**Use the Parameter Panel sidebar options for additional functions:**
* **Reset Value:** When this option is not dimmed, it means the parameter has been adjusted from its default value. Tap to reset it. (Or, reset a parameter by pressing its respective Knob 1\~8 below the Inspector.)
* **Learn Controller:** Tap "Learn" to create an assignment to an onboard or externally connected controller device, such as a footswitch, expression pedal, trigger, or MIDI. See the [**Learn Controller**](https://manuals.line6.com/en/helix-stadium/VERSION/bypass-and-controller-assign.md#quick-controller-assign) section for details.
* When the parameter includes a Controller assignment, adjustable **Minimum** and **Maximum** indicators appear on the slider (such as the "Heel" and "Toe" values when assigned to an expression pedal). Tap and drag these to adjust the Min and Max values.
![Min-MaxSliderIndicators.png](Min-MaxSliderIndicators.png)
Min and Max controller adjustment
* **Clear Controllers:** Tap to clear all existing Controller assignments from the parameter.
* **Snapshot Control:** When the switch is disabled (left position, the default setting), the parameter is excluded from Snapshot Control---meaning, its value is *not* stored and recalled with Snapshot changes. Toggle the switch as enabled (right position) if you want to be able to store up to eight different values to be recalled with Snapshots 1\~8. You'll see the parameter's value appear in white and in brackets when the Snapshot Control is enabled for the parameter ![SnapshotEnabledValue.png](SnapshotEnabledValue.png) . Note that you can alternatively **press while turning** the parameter's respective Knob 1\~8 to enable it for Snapshot Control. Also, see the [**Snapshots**](https://manuals.line6.com/en/helix-stadium/VERSION/snapshots.md) page.
### ![Item 3](03.png) **Access a Block's Action Panel**
Tap once on the currently selected block or double-tap an unselected block to open its **Action panel**. The panel offers several commands and functions for the block, such as Copy, Paste, Clear, configuring User Default settings, and more, as covered in the following sections.
![Action_Panel_Reverb.png](Action_Panel_Reverb.png)
An effectn effectn effect block's pop-up Action panel is displayed
## Bypassing a Block
There are a few methods for bypassing a block:
* Within the Home View - Edit screen, select a block and tap its **Bypass** button ![The Bypass button](BypassButton.png) at the right of the Inspector.
* When Stadium is set for [**Stomp Footswitch Mode**](https://manuals.line6.com/en/helix-stadium/VERSION/top-panel-and-footswitches.md#0e1bbb7d-6368-4056-89a7-94f3630b5291), you can ***press*** the footswitch assigned to any effect block within your preset to toggle its bypass state.
When bypassed, the block (and its Inspector parameters, when the bypassed block is selected) appears dimmed, as shown below. Additionally, when Stadium is in Stomp Footswitch Mode, the assigned footswitch's LED and label appear dimmed when the block is bypassed.
![BlockBypassed.png](BlockBypassed.png)
A bypassed block and its parameters appear dimmed
**Tip:** A handy trick is to "Merge" switch assignments and toggle multiple blocks' bypass states with one Stomp footswitch simultaneously. See the following [**Assigning the Block to a Switch**](https://manuals.line6.com/en/helix-stadium/VERSION/building-and-editing-tones.md#assign-switch) section.
## Moving Blocks
Experiment further with re-ordering blocks in the path or changing the path routing.
* **To move a block to a new position on its current path**: Simply tap and drag any Amp, Cab, Effect, or Mix block left or right on the current path. Other blocks automatically move to create a new empty space for your block, allowing you to drop the block into the desired spot.
![The Modulation block is shown being dragged to a new position on Path 1A](MovingBlockInPath.png)
Dragging a Modulation block from post to pre position
* **To move a block to a different path**: Tap and drag a block up or down to either a parallel or another main target path destination.
* **Parallel Path:** Drag downward from Path 1A or 2A, and a parallel path is automatically created with its own Split and Merge blocks. Drop the block onto the parallel path to move it there. See the following [**Signal Path Routing**](https://manuals.line6.com/en/helix-stadium/VERSION/signal-path-routing.md) for the many possibilities for using parallel paths.
* **Path 1A - Path 2A:** Tap and drag a block up or down to the opposite main Path. For example, if you drag the modulation block down from Path 1A, you'll see an empty block location appear as you hover over Path 2A, where you can drop it. If a parallel Path 2B already exists, you can drag and drop the block there.
## Copying and Pasting a Block
Blocks from one path can be copied and then pasted into the same path, the other path, or a path in an entirely different preset.
1. **Access a block's Action Panel:** Double-tap on the block (or, if the block is already selected, tap it once).
![Action_Delay.png](Action_Delay.png)
The Action panel for a Delay block is displayed
2. **Tap the Copy Block command.**
3. **Select a destination** : Double-tap on the desired empty block location to open the Action panel (as shown below left). The destination can be on any path within the current or a different preset. Then **tap the Paste Block command.** A copy of the block appears at the new location (shown below right).
* The original block's parameter settings, controller, and snapshot assignments are retained for the new copied block. Any existing bypass switch assignment is *not* retained on the pasted block.
![The Action panel for an empty block location is displayed](Action_EmptyBlock.png)
The Action panel for an empty block location is displayed
![A new instance of the Delay block is copied to Path 2A](PastedDelay.png)
A new instance of the Delay block is copied to Path 2A
**Tip:** Input, Output, Split, Merge, and Looper type blocks can also be copied and pasted. If the destination path's DSP cannot accommodate the copied block, the header will briefly display a DSP full alert---please see [**Dynamic DSP**](https://manuals.line6.com/en/helix-stadium/VERSION/dynamic-dsp.md).
## Clearing Blocks
There are several ways to remove an existing block.
* **Drag an individual block off screen:** Tap and drag any block quickly toward the top or bottom edge of the Main Display. Once you see the red "Clear" indicator ![ClearBlockIndicator.png](ClearBlockIndicator.png) appear, release the block to clear it.
* **Use the Action panel to clear an individual block** : Double-tap on a block to open the Action panel and select the **Clear Block** command.
* **Use the Action panel to clear all blocks** : Double-tap on any block to open the Action panel and select the **Clear All Blocks** command. A pop-up alert will ask you if you're sure you want to clear all blocks.
![The alert to clear all blocks](ClearBlocksAlert.png)
The alert to verify that you want to clear all blocks
When you tap **Yes**, all blocks on all paths are cleared, with the exception of existing Input and Output blocks, which remain with their current settings.
**Important!** Tapping the **Undo** button ![UndoButton.png](UndoButton.png) at the top of the screen will restore a cleared block. However, once a block is cleared, its Bypass/Stomp/Controller Assignments are not restored via Undo.
## Creating User Default Settings
Whenever you add a block to your tone and select a model, all the model's parameters are loaded with a specific set of "Factory Default" values. If you find yourself constantly re-tweaking your commonly used models the same way, you can customize a model's "User Default" settings to define its new defaults (excluding Input, Output, Split, or Merge Mixer blocks' settings) so the model loads that way every time.
1. **Select any block and tweak it exactly how you like:** Configure any of the model's parameters and bypass state. (Existing MIDI, bypass, snapshot, and controller assignments are ***not*** saved with the User Default settings.)
2. **Tap the selected block again to open its Action panel:** Select the **User Default** command. Your current parameter settings are now saved as the default for all future uses of the model. (Existing presets that already include the model are not affected.)
* **To return a model to its original Factory Default settings:** Tap the selected block again to open its Action panel and select the **Factory Default** command to reset it for future uses of the model.
**Note:** When changing a model between User Default and Factory Default (or vice versa) the settings for the current instance of the model update immediately, with the exception of the model's Bypass state. The Bypass state remains unchanged since we figure you probably don't want that to change on the current block. On the next use of the model, all its configured User/Factory default settings, including the Bypass state, are used.
**Tip:** Alternatively, you can create a **Favorite** . This allows you to customize a model's parameters, bypass state, snapshot, bypass, and controller assignments, and custom-name the model and add it to the Favorites menu to make it easily accessible via the Model List. Please see the [**Favorite Blocks**](https://manuals.line6.com/en/helix-stadium/VERSION/favorites.md) page for details.
## Assigning a Block to a Switch
You can use the block's Action panel to quickly **create** , **merge** , or **replace** an existing block's switch assignment(s). For complete details on creating assignments, please see the [**Bypass/Control Assignment**](https://manuals.line6.com/en/helix-stadium/VERSION/bypass-and-controller-assign.md)section. To follow are steps for merging multiple assignments to one switch.
### Merging Blocks' Switch Assignments
Instead of each block having its own Stomp switch assignment, you can "merge" their assignments to simultaneously toggle two or more blocks on/off.
1. Double-tap on one of your blocks to open its Action panel and select the **Assign to Switch** command ![Assign To Switch command](Action_AssignToSwitch.png) . The Assign to Switch dialog offers the options to do a quick Bypass assign to a Stomp switch, MIDI Note, or CC:
![Action_AssignToSwitchDialog.png](Action_AssignToSwitchDialog.png)
The Assign to Switch dialog - Merge and Latching options selected
2. Select the **Merge** and **Latching** options, and then press the Stomp footswitch that is already assigned to another block to merge both blocks to the switch. You'll see that the footswitch label has been changed to '**MULTIPLE (2)'** to indicate that two blocks are assigned.
**Tip:** If you want to simultaneously toggle one block on and the other off, such as to switch between two different Distortion blocks, tap on one blocks Bypass button within the Inspector and set its bypass state is set opposite to the state of the other block.
### Using Snapshot Bypass
By default, the Action Panel's **Snapshot Bypass** switch is enabled (in the right position ![Snapshot Bypass Switch - enabled](SnapshotBypassSw_On.png) ) for all effect blocks, allowing the Bypass state to be automatically recalled via snapshots. Toggle this switch to the left to disable snapshot control of the selected block's bypass state.
**Note:** The Helix Stadium Snapshots feature is a big enough topic to warrant its own section. Please see the [**Snapshots**](https://manuals.line6.com/en/helix-stadium/VERSION/snapshots.md) page.
