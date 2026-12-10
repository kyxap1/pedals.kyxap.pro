 Breadcrumbs
# [] The Song List
[[panel-content]]
**Important!** If you haven’t yet loaded songs into Helix Stadium, read [**Creating a Song in the Helix Stadium App**](/en/helix-stadium/live/song-view) first!
From the main Song screen, tap the current song’s name at the top of the display to open the Song List screen. The Song List lets you search, load, play, manage, and organize all your songs and playlists. You can also create playlists that reference the song files in your SONG LIBRARY folder, making it easy to manage their playback order and behaviors for your sets, rehearsals, and jams. <IMG 29612fd5_SongLibrary_Annotated.png 666x401 alt='SongLibrary_Annotated.png'> Song List
 <IMG 1c24bf06_01.png 34x33 alt='Item 01'> **Search Songs**: Tap the Search Songs field and enter your search terms to filter the selected SONG LIBRARY folder or playlist songs listed in the center column.
 <IMG 549a51fc_02.png 34x33 alt='Item 2'> **SONG LIBRARY Folder:** This is your main folder, containing all your saved song files (up to 512, depending on song length, number of tracks, and the size of your microSD card).
 <IMG fd2ec0ac_03.png 34x33 alt='Item 3'> **Playlists:** Up to 127 playlists can be added to create collections of “aliases” of your original SONG LIBRARY files. Playlists are much like those in Spotify or Apple Music—they don’t contain the song files themselves but instead “collect” songs in a certain order for playback. Up to 127 song aliases can be added to a playlist.
[[panel-content]]
**Important!** Note that, once you edit and save changes to a Song (adding flags, editing flag parameters, changing tempo, etc.), those changes are reflected in all playlist instances of the song. Deleting a song from the SONG LIBRARY folder will remove all alias instances of the song from playlists. However, clearing songs from a playlist will not delete the original reference song file from the SONG LIBRARY folder.
 <IMG 54fd8273_04.png 34x33 alt='04.png'> **Song Column:** All songs within the selected SONG LIBRARY or playlist folder appear in this column.
-
Swipe up and down to scroll, and tap a song once to cue it.
-
Double-tap a song in the Song List to load it and exit to the main Song screen. If the previous song was already playing, the new song starts playback on load; if playback was not active, the new song loads but does not start playing automatically.
 <IMG 4f2aeb7d_05.png 34x33 alt='05.png'> **Current Song Indicator:** The currently loaded song displays a white speaker icon <IMG 121f5eaa_Curent%20Loaded%20Song.png 299x37 alt='Curent song indicator'> .
 <IMG 9378171c_06.png 34x33 alt='Item 6'> **End of Song:** Tap a song's End of Song icon to the right of the song name, and the End of Song panel appears. The selected action determines the behavior when playback reaches the end of the current song, as described below.
[[panel-content]]
**Note:** Changing the End of Song action is the same as setting the End of Song parameter for the song's [**End Flag**](/en/helix-stadium/live/flags). This icon also appears in the End Flag's inspector header. <IMG ed647ba5_SongList_EndActions.png 640x400 alt='SongList_EndActions.png'> Song List > End of Song panel
-
 <IMG a012e4e7_PuaseAtEnd.png 37x34 alt='PuaseAtEnd.png'> **Pause (default):** The song pauses at the end and does nothing, maintaining the current preset or snapshot. Pressing Play then loads the next song's assigned preset/snapshot or any other flags at the very beginning of the timeline (if any) and immediately starts song playback.
-
 <IMG fe0ef805_PlayNext.png 39x42 alt='PlayNext.png'> **Play Next:** The next song (with any assigned preset/snapshot) starts automatically; if the last song is set to "Play Next," the playlist repeats, and Song 1 plays.*
-
 <IMG 7b6f382e_CueNext_Pause.png 37x44 alt='CueNext_Pause.png'> **Cue Next:** Similar to Pause at End, except it preloads the next song's preset/snapshot or any other flags at the very beginning of the timeline (if any) and waits for a play command to start playback. If the last song is set to "Cue Next," the playlist repeats, and Song 1 is cued, awaiting a Play command.
-
 <IMG 16759925_RepeatSong.png 44x46 alt='RepeatSong.png'> **Repeat:** The current song automatically restarts from the beginning.
-
 <IMG 418e4e28_CueSame_Pause.png 45x43 alt='CueSame_Pause.png'> **Cue Same:** Returns to the beginning of the current song and preloads its initial preset/snapshot or any other flags at the beginning of the timeline (if any), but waits for a Play command to start playback.
[[panel-content]]
*******Important!** Stadium won’t nag you with pop-up dialogs constantly reminding you to save a song before loading another.** Just remember always to save your current song to retain any edits you’ve made before another is loaded!**
 <IMG 87069764_07.png 34x33 alt='Item 7'> **Sidebar Options:** Tap to perform the following functions for the selected song.
-
**Manage Playlists:** Tap to display the Manage Playlists screen, where you can select playlists to delete or rearrange them. See the following **Managing Playlists** section.
-
**New Playlist:** Tap to create a new playlist folder. Type in a name, tap <IMG 6466b654_DoneButton.png 110x33 alt='The Done button'> , and the new, empty playlist is added at the bottom of the list in the left column.
-
**Duplicate Playlist:** (Available when a playlist is selected.) Tap to select the desired playlist in the left column. Tap to duplicate the selected playlist, and a duplicate playlist is added, containing duplicate alias copies of all the original playlist's songs.
-
**Manage Songs:** Tap to display the Manage Songs screen, where you can select songs to copy to playlists, delete, or rearrange them. See the following **Managing Songs** section.
-
**Rename Song:** Tap to rename the current song.
## [Managing-Playlists] Managing Playlists
The Manage Playlists screen lets you reorder and clear playlists.
1.
From the Song List’s sidebar, tap <IMG ccd3c01d_ManagePlaylistsCommand.png 211x40 alt='The Manage Playlists command'> . You’ll see a checkbox appear to the left of each Playlist, and a “drag” icon <IMG c58b6477_PlaylistDragIcon.png 45x44 alt='Drag icon'> to the right. <IMG 8d9b2d04_Manage%20Playlists.png 640x400 alt='Manage Playlists.png'> Song List > Manage Playlists
1.
**To reorder playlists: **Tap to “check” the checkbox of any playlist that you wish to move or clear. Tap <IMG 93e0c752_Sidebar_SelectAll.png 85x27 alt='The Select All command'> or <IMG 3d536d02_Sidebar_DeselectAll.png 97x25 alt='The Deselect All command'> to check/uncheck all playlists.
-
Tap any checked playlist’s drag icon <IMG 96cad86a_PlaylistDragIcon.png 45x44 alt='Drag icon'> and drag up/down to move all checked playlists together.
-
Tap the sidebar’s <IMG 49a10837_Sidebar_ClearPlaylists.png 103x30 alt='The Clear Playlists command'> to clear the checked playlists. Note that deleting a playlist’s songs does not delete their original, referenced song files from the SONG LIBRARY folder.
-
Tap <IMG 3ffbe3e6_DoneButton.png 110x33 alt='The Done button'> when complete.
## [Managing-Songs] Managing Songs
1.
From the sidebar, tap <IMG d771eadc_ManageSongsCommand.png 193x37 alt='ManageSongsCommand.png'> . You’ll see checkboxes appear to select one or more songs and “drag” icons <IMG 64bc0bfd_SongDragIcon.png 39x40 alt='Song drag icon'> to the right, which allow the selected songs to be dragged to reorder or copy into playlists. Tap <IMG 3288e319_Sidebar_SelectAll.png 85x27 alt='The Select All command'> or <IMG 3e392cd3_Sidebar_DeselectAll.png 97x25 alt='The Deselect All command'> to check/uncheck all songs. <IMG c3359c40_Manage%20Songs.png 640x400 alt='Manage Songs.png'> The Manage Songs screen
**To add songs to a playlist:** Tap to check the desired songs and drag any checked song’s drag icon <IMG ca262b8b_SongDragIcon.png 39x40 alt='Song drag icon'> over to a playlist in the left column.
1.
**To create a new playlist and add songs to it:** Check all songs you wish to include, then tap <IMG 6949291c_Sidebar_CreatePlaylists.png 111x29 alt='The Create Playlist command'> . Enter a name for your new playlist and tap <IMG 6466b654_DoneButton.png 110x33 alt='The Done button'> .
[[panel-content]]
**Note:** The currently loaded song appears with a speaker icon <IMG b488269d_SpeakerIcon.png 19x20 alt='Speaker icon'> rather than a checkbox. The current song cannot be selected for adding to a playlist or for deletion.
1.
**To reorder or delete songs within the current song list:** Check any song(s) you wish to move or clear.
1.
Tap on any drag icon <IMG ca262b8b_SongDragIcon.png 39x40 alt='Song drag icon'> and drag up/down to move all songs.
-
Tap <IMG ac3c893f_Sidebar_DeleteSongs.png 98x28 alt='The Delete Songs command'> to delete the checked songs. Note that deleting songs from the SONG LIBRARY folder deletes all alias copies of the songs from all playlists. (The currently loaded song cannot be deleted.) Deleting songs from a playlist folder does not delete their original, referenced song files from the SONG LIBRARY.
1.
Tap <IMG 1b28f56b_Button_Done.png 235x70 alt='The Done button'> when complete.
