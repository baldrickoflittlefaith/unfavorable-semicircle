"""Writes claims.tsv: every finding graded proven or very likely, in whole or in part, and its chain of checks.
Run from the project folder: python3 -B analysis/proof-chains/make.py

A step in CHAINS is one row of checks/PAGE/checks.tsv, written PAGE/PROGRAM or PAGE/PROGRAM~words of the column "shows".
A step that begins with @ is a program block on a page: @PAGE#ANCHOR|program|time|what to look for.
The wiki's builder (wiki/cites.py, chains) draws the tables on proofs.md from claims.tsv and checks.tsv, so that no figure stands twice.
Findings are known by the beginning of their text: the numbers are those of analysis/readable-checks/gaps.tsv.
state: complete; other file (complete with a program file of another maker or a speech model); in part; open.
For "other file", words that begin with "Needs" name that file and stand in place of the general sentence of wiki/chains.py."""
import csv, html, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

READ = "@repeat#hidden-text|read_text.py DIFF|1 s|The Gettysburg Address"
C = {   # finding: (steps, state, what the steps do not cover)
 1: ("poem/read_poem.py", "in part", "The blocks of 235 blanks between the characters"),
 2: ("holdout/solve_holdout.py; holdout/read_holdout.py~Each second", "complete", ""),
 3: ("poem/read_poem.py; holdout/solve_holdout.py; holdout/read_holdout.py~Each second", "complete", ""),
 4: ("poem/read_poem.py; crem/crem_order.py", "in part", "Lines 1 to 6. The program shows the order of lines 7 to 12 and needs a speech model of 3 GB. That these words are spoken rests on longer tests and on listening"),
 6: ("dual/dual_sentence.py", "complete", ""),
 7: ("clean/clean_lists.py~GREET", "complete", ""),
 8: ("clean/clean_words.py", "complete", ""),
 9: ("clean/clean_lists.py~MS-DOS", "complete", ""),
 10: ("quot/quot_text.py", "complete", ""),
 11: ("crimp/read_crimp.py", "complete", ""),
 12: ("cab/static_letters.py; mul/static_letters.py", "complete", ""),
 13: (READ + "; @neo#|read_text.py letters|2 min|The text in NEO; @azo#|read_text.py letters|28 s|The text in AZO 0. The same command reads AZO 1 to 4", "complete", ""),
 14: ("@repeat#hidden-text|read_text.py PORT|1 s|help me; @hidden-text#|read_text.py marks|1 s|The words in RUN and NODE", "complete", ""),
 15: ("unknown-voice/one_recording.py; nil/one_recording.py; unknown-voice/count_corrections.py", "in part", "The comparison of all 77,423 clips with the recording. `one_recording.py FOLDER videos.csv` makes it for any clips"),
 16: ("unknown-voice/one_recording.py; brill/one_recording.py~50000", "complete", ""),
 17: ("@unknown-voice#check-this-page|one_recording.py, its third result|33 s|The pitches from 1,800 to 4,700 Hz are weaker than those on either side", "in part", "That the edges are too sharp for a poor microphone. This is a judgment about the measured edges"),
 18: ("letters/letters_as_random.py", "in part", "The 2.3 million ways of reading and the 1.8 million alignments. The long programs that searched have no short form"),
 19: ("missing-repeats/missing_repeats.py~35 black; missing-repeats/missing_repeats.py~season 9", "in part", "The other seasons with visible dots. They have over 40,000 videos, many of them too dark for the dot to be seen. Where it is seen, luck would give only about 15 exact repeats, against one found"),
 20: ("nil/one_recording.py; posting-machine/random_letters.py~The random number generator; posting-machine/random_letters.py~The starting number; posting-machine/random_letters.py~5,804; posting-machine/random_letters.py~7,653; posting-machine/random_letters.py~1,394; posting-machine/random_letters.py~RIA", "complete", ""),
 21: ("april-10/clock_titles.py~Each title", "complete", ""),
 22: ("april-10/clock_titles.py~The clips; april-10/april_colors.py", "complete", "264 clips whose time of posting is not known, and one more that got no place. For the colors, few clips of NIL are saved there, so the program also compares BRILL, which has the same picture"),
 23: ("brill/pauses.py", "complete", ""),
 24: ("nil/one_recording.py; el/one_recording.py; ria/one_recording.py; lee/one_recording.py; april-10/one_recording.py; brill/one_recording.py~50000", "complete", ""),
 25: ("nil/one_recording.py; point/point_letters.py", "complete", ""),
 26: ("brill-49999/voice_in_video.py", "complete", ""),
 28: ("lock/lock_picture.py; @repeat#pictures-of-2022|fresh.py|2 s|Quarter turn 0.102 and 0.106, imitation -0.017 and 0.012", "complete", ""),
 29: ("@repeat#pictures-of-2022|fresh.py|2 s|Rhythm 2 degrees out of place, imitation 44", "complete", ""),
 30: ("june-2022/golden_of_2022.py", "complete", ""),
 32: ("third-channel/stray_dots.py~fewer; third-channel/stray_dots.py~In the accepted; third-channel/stray_dots.py~In FMI", "complete", ""),
 33: ("third-channel/stray_dots.py~NODE", "complete", ""),
 34: ("true-sizes/picture_size.py~PORT; true-sizes/picture_size.py~RUN; fmi/repeats_out.py; revi/repeats_out.py; third-channel/repeated_frames.py", "in part", "AZO, which has no stray dots, and SECOND. That no accepted picture or shape was made at 25 frames a second rests on a survey of 340 files"),
 35: ("root/which_copy.py", "complete", ""),
 36: ("run/which_copy.py", "complete", ""),
 37: ("posting-machine/posting_waits.py", "in part", "That one script did it, which is concluded from the even waits. LEE, and the numbers of DEPTH that were posted again in November 2016, are not among the 20,127 tweets"),
 38: ("twitter/count_tweets.py; twitter/count_tweets_later.py", "complete", ""),
 39: ("depth/depth_again.py", "complete", "The exact first number, and that nothing else was posted in between. A tweet of November 14, 2016, and a Reddit post that names DEPTH 28189, both on the page of DEPTH, support the repeat"),
 40: ("lee/clip_pictures.py", "in part", "The last number, 16383. It is given to the program and not found by it. The highest clip held is 16323, and the number rests on two people who named it on March 24, 2016, as the page of LEE says"),
 41: ("google-plus/page_code.py; google-plus/decode_posts.py", "complete", "The page of the other video stands in for RELOCK's own. The tags that name RELOCK are printed by the program"),
 42: ("poem/read_poem.py; google-plus/decode_posts.py; poem/scattered_signs.py", "complete", ""),
 43: ("brill/brill_picture.py", "complete", ""),
 44: ("brill/count_lost.py", "complete", ""),
 45: ("brill/voice_in_video.py", "complete", ""),
 46: ("brill-49999/brill_dots.py", "complete", ""),
 47: ("brine/brill_dots.py", "complete", ""),
 48: ("brill/brill_dots.py", "complete", ""),
 49: ("n-brill/voice_in_video.py", "complete", ""),
 50: ("original-series/count_lost.py", "complete", ""),
 51: ("true-sizes/picture_size.py~HARVEST; true-sizes/picture_size.py~BROTHER; lock/picture_size.py; relock/picture_size.py; belt/bars.py; true-sizes/picture_size.py~PORT", "in part", "BRINE, DUAL and BRILL 49999, and who changed the speed. The programs show the two speeds; the maker or YouTube is a conclusion from the rates that YouTube keeps"),
 53: ("brine/speed_rule.py; lock/speed_rule.py; relock/speed_rule.py; brill-49999/speed_rule.py; brother/speed_rule.py; fond/speed_rule.py; dual/speed_rule.py; belt/speed_rule.py", "in part", "The other videos of BRINE. That the rule is Shotcut's was read in its source code. When tried one by one, all 32 videos of BROTHER, eight of FOND, ten of DUAL and 25 of ⊕BELT give the same answer"),
 54: ("exploits/stated_sizes.py", "complete", "The two totals, which depend on the files held. With a folder in place of the names, the program reads every video in it; its run of December 25, 2026, over the files from the Internet Archive read 100,185 MP4 and 278 WebM files and found no difference"),
 55: ("lock/lock_picture.py; lock/picture_size.py; relock/picture_size.py; true-sizes/picture_size.py~PORT; golden/picture_size.py", "in part", "BRINE and the long BRILL 49999"),
 56: ("true-sizes/picture_size.py~HARVEST; depth/depth_in_harvest.py", "complete", ""),
 57: ("true-sizes/picture_size.py~BROTHER", "complete", ""),
 58: ("fmi/repeats_out.py; revi/repeats_out.py", "complete", ""),
 59: ("strand/repeats_out.py; strand/strand_clips.py", "complete", ""),
 60: ("bring/bring_picture.py~73.5", "complete", ""),
 62: ("true-sizes/picture_size.py~RAPID; loyal/picture_size.py", "complete", ""),
 63: ("fold/row_length.py", "complete", ""),
 64: ("brill/brill_picture.py", "complete", ""),
 65: ("brill/enlarged.py", "in part", "The search in other pictures. That the borders lie 4 pixels apart is given to the program"),
 66: ("depth/depth_in_harvest.py; depth/one_source.py", "in part", "The dates of the posts, which stand in the numbers of the tweets and on the page of HARVEST. That one private file was shared is a conclusion from the two comparisons"),
 67: ("harvest/harvest_reservoir.py", "in part", "How the reservoir was found"),
 68: ("harvest/art_line.py", "in part", "The article's versions between the two dates. The program prints the addresses at which each change can be seen on Wikipedia; it does not fetch them"),
 69: ("harvest/picture_size.py; jalvinsach/picture_size.py; harvest/marks_of_harvest.py", "complete", ""),
 70: ("harvest/turned_copy.py", "complete", ""),
 71: ("jalvinsach/picture_size.py", "complete", ""),
 72: ("harvest/marks_of_harvest.py; jalvinsach/rows_and_grid.py", "complete", ""),
 73: ("574016/first_row.py", "complete", ""),
 74: ("brother/picture_size.py; brother/copied_parts.py", "complete", ""),
 75: ("brother/slanted_lines.py~no layer", "complete", ""),
 76: ("brother/slanted_lines.py~octagon; brother/two_directions.py", "in part", "GOLDEN and HARVEST, whose panels must be taken apart first, and pictures with fewer than 256 rows. Of 20 pictures turned as a test, the longer program recognized four, so a turned picture can be missed"),
 77: ("bring/bring_picture.py~turned", "complete", ""),
 78: ("loyal/picture_size.py; loyal/copied_parts.py~One strip; loyal/copied_parts.py~No part", "in part", "Eight of the 12 other pictures. In RAPID, BROAD and JALVINSACH regular patterns agree with themselves when they are moved, so the program alone does not decide there"),
 79: ("lock/picture_size.py; lock/copied_parts.py; relock/picture_size.py; relock/copied_parts.py", "in part", "The exclusion of a mask and of compression"),
 80: ("golden/picture_size.py; golden/golden_parts.py~two pictures woven", "complete", ""),
 81: ("golden/tiny_text.py; dual/dual_sentence.py", "in part", "The search of the other pictures for such lines, which needs the typeface Verdana. It is not free and cannot be offered here"),
 82: ("golden/picture_size.py; golden/dual_in_golden.py; golden/golden_parts.py~two pictures woven; golden/golden_parts.py~A rectangle", "complete", ""),
 83: ("golden/golden_parts.py~The bottom right", "complete", ""),
 84: ("golden/golden_parts.py~two versions", "complete", ""),
 85: ("golden/hidden_dots.py", "in part", "The other panels. The longer programs find a gain in all of them, and this short one a loss in the bottom left"),
 86: ("fond/picture_size.py; @fond#repeating-the-result|fond_read.py|49 s|The picture and the letters; fond/fond_surface.py; fond/lines_settle.py", "complete", ""),
 87: ("fond/fond_xor.py", "complete", ""),
 88: ("stabilitory-newing/bars.py", "complete", ""),
 89: ("stabilitory-newing/bars.py; stabilitory-newing/bar_colours.py", "in part", "The picture put back in color. For 86% of the pixels of ⊕RATE at least one of the three values is estimated"),
 90: ("sn-brother/two_kinds.py", "complete", ""),
 91: ("@moth#worked-example-from-a-frame-to-a-square|chart.py|64 s|The color chart; moth/moth_order.py", "in part", "The search for a second picture in all 55 videos of nine hours each, which takes hours to decode. `moth_order.py` predicts the frames of the first and the last"),
 93: ("delock/delock_grid.py; delock/delock_slide.py", "complete", ""),
 94: ("upright/upright_tile.py", "complete", ""),
 95: ("upright/upright_tile.py", "complete", ""),
 96: ("brother/picture_size.py; brother/older_colours.py", "complete", ""),
 97: ("lock/lock_dots.py", "complete", ""),
 98: ("sqen/sqen_halves.py", "complete", ""),
 99: ("numbered-second-channel/same_streams.py", "complete", ""),
 101: ("true-sizes/picture_size.py~RAPID; rapid/bar_rows.py", "complete", ""),
 102: ("lanyard/frame_rhythm.py; lanyard/lanyard_cycle.py", "complete", ""),
 103: ("hull/frame_rhythm.py", "complete", ""),
 104: ("recover/frame_rhythm.py; recover/recover_parts.py~The first stripes", "complete", ""),
 105: ("recover/recover_parts.py~The flicker", "complete", ""),
 106: ("season-7/restart.py", "complete", ""),
 108: ("", "open", "The program is a model trained on ordinary pictures. Its learned weights, 34 MB, lie in the project under `analysis/straighten2/weights`. PyTorch, a graphics card and several hours of computing are needed, and the test was run once"),
 110: ("", "open", "No short program repeats it. `st.py` needs hours for the four seasons, and `straighten2` needs PyTorch, a graphics card and its learned weights"),
 112: ("cullet/shared_sides.py; cullet/cullet_sound.py", "complete", ""),
 113: ("cullet/shared_sides.py; cullet/blender_squares.py", "in part", "The count of 36 pieces and the shapes made in Blender"),
 114: ("stem/shape.py", "complete", ""),
 115: ("stem/shape.py; stem/stem_discs.py", "complete", ""),
 116: ("point/point_shape.py", "complete", ""),
 117: ("point/point_shape.py; point/blender_squares.py; point/box_order.py", "complete", ""),
 118: ("point/point_end.py", "complete", ""),
 119: ("breadth/shared_sides.py; breadth/breadth_check.py", "complete", ""),
 120: ("breadth/breadth_hues.py; breadth/breadth_width.py", "in part", "The share of 82%, which can be measured only against a calculated model of the shape"),
 121: ("breadth/breadth_hues.py; breadth/flat_count.py", "complete", "That no whole ring is missing between the two videos, and that the count begins at the first whole ring"),
 122: ("@dual#one-closed-solid|dual_shape.py|53 s|DUAL.obj, 769 x 769 points and 197,120 triangles; dual/dual_layers.py", "in part", "That the solid is closed, and where one layer ends. Both rest on longer programs in analysis/dual-raw"),
 123: ("dual/dual_mirror.py", "in part", "The share of 48%, which is measured inside the solid, and the comparison with 4,183 free models of other makers, which are not offered here"),
 125: ("locus/locus_copies.py", "complete", ""),
 126: ("fend/fend_shape.py~The second; locus/box_order_videos.py; dual/box_order_videos.py", "complete", ""),
 127: ("fend/fend_shape.py", "complete", ""),
 128: ("fend/fend_layer.py", "in part", "That the layer is Remesh's lid. This rests on a list that Blender 2.79b made from the chart"),
 129: ("slim/slim_surface.py", "complete", ""),
 130: ("slim/slim_surface.py; slim/shared_sides.py", "complete", ""),
 131: ("slim/slim_surface.py; slim/tint_after_turn.py; slim/round_seven.py", "complete", ""),
 132: ("slim/first_frames.py; fend/first_frames.py", "complete", ""),
 133: ("", "open", "The comparison needs 4,333 free models from other makers, which are not offered here. SLIM's own surface is offered as `slim_surface.obj`"),
 134: ("diagonal/shared_sides.py", "complete", ""),
 135: ("diagonal/two_passes.py", "in part", "The comparison with a list that Blender wrote"),
 136: ("moth/moth_order.py", "complete", ""),
 137: ("harvest/picture_size.py; harvest/dark_bands.py", "complete", ""),
 138: ("handshake/same_sound.py; handshake/same_piece.py~LONE; handshake/same_piece.py~FOLD; handshake/same_piece.py~MOTH; handshake/same_piece.py~574016; jalvinsach/two_sounds.py", "complete", ""),
 139: ("depth/depth_files.py; brine/brine_under_hiss.py", "complete", ""),
 140: ("brine/brine_under_hiss.py", "in part", "That the recording is not a computer file. The search for stored values was made by eight long programs, and that none were found must be taken on trust. The program here shows the recording going on from video to video, but does not measure the pauses"),
 141: ("depth/depth_files.py; brine/brine_under_hiss.py; brine/brine_parts.py", "in part", "One of the 27 pieces, file 51 before 52 in BRINE 2. There little but the hum is heard, and other pieces fit as well"),
 142: ("depth/depth_files.py", "complete", ""),
 143: ("@harvest-sound#repeating-the-measurements|harvest_layers.py|3 min|The recordings at their places in HARVEST", "in part", "The count of the 15 repeats"),
 144: ("@harvest-sound#repeating-the-measurements|harvest_layers.py|3 min|The recordings at their places in HARVEST; @harvest-sound#the-slowest-layer|harvest_slow_short.py|61 s|The slowest layer", "in part", "The list of the 28 and 38 tones"),
 145: ("slim/same_sound.py~SLIM 3; slim/same_sound.py~SLIM 1", "complete", ""),
 146: ("delock/redloc_delock.py", "complete", ""),
 147: ("delock/season_20.py", "complete", ""),
 148: ("delock/season_20.py", "complete", ""),
 149: ("delock/season_21.py", "in part", "The stretching itself, 40 to 50 times. Within the clips the place in DELOCK moves too little to be measured by a short program. The program shows where in DELOCK the same pitches sound"),
 150: ("port/sound_loop.py; holdout/sound_loop.py; jalvinsach/two_sounds.py; jalvinsach/known_repeat.py; golden/known_repeat.py", "complete", ""),
 151: ("port/port_end.py", "complete", ""),
 152: ("fond/sound_loop.py", "complete", ""),
 153: ("rate/rate_sound.py", "in part", "The joins of ⊕BROTHER's soundtracks into three longer pieces, the phrase of 39 beats, and the comparison of 588 soundtracks. The program covers the part taken from ⊕BROTHER 16"),
 154: ("belt/same_sound.py~BELT 15; belt/same_sound.py~BELT 2's; belt/belt_order.py", "complete", ""),
 155: ("brother/one_pulse.py", "complete", ""),
 156: ("brother/same_recordings.py; moth/same_recordings.py", "complete", ""),
 157: ("strand/same_sound.py", "complete", ""),
 158: ("limit/limit_repeat.py", "complete", ""),
 161: ("holdout/same_sound.py; holdout/read_holdout.py~Each second", "complete", ""),
 162: ("holdout/read_holdout.py~Each second; holdout/holdout_order.py", "complete", ""),
 163: ("holdout/holdout_order.py", "in part", "That each file held 250 characters with line ends, commas and periods. The program shows files of about 240 heard characters"),
 164: ("holdout/holdout_unreal.py", "complete", ""),
 165: ("relock/relock_silences.py; relock/relock_breaks.py; relock/relock_tones.py", "in part", "The exact place at which the sound goes on from 15:00 to 17:30, where it is nearly empty. That it is a computer file is concluded from the tones, and the file is not known"),
 166: ("lone/lone_handshake.py", "complete", ""),
 167: ("jalvinsach/two_sounds.py", "in part", "The separation of the two sounds. The slowing is given to the program and confirmed by the fit of the handshake"),
 168: ("dual/dual_sentence.py; dual/dual_noise.py", "complete", ""),
 169: ("dual/dual_noise.py", "in part", "The trace of the slowing in pieces of 23.4 milliseconds"),
 170: ("dual/value_clock.py; jalvinsach/value_clock.py; lone/value_clock.py; loyal/value_clock.py; per/per_clock.py", "complete", ""),
 171: ("lock-sound/lock_beneath.py", "complete", ""),
 172: ("crimp/crimp_pauses.py", "complete", ""),
 173: ("recover/recover_tones.py; recover/recover_rounds.py", "in part", "The search in 580 other soundtracks, for which all of them must be fetched"),
 174: ("wingset/wingset_beat.py; wingset/wingset_values.py", "complete", ""),
 175: ("run/upside_down_echo.py", "complete", ""),
 176: ("sn-brother/one_filter.py", "complete", ""),
 177: ("belt/belt_factor.py", "complete", ""),
 178: ("revi/revi_sides.py", "complete", ""),
 179: ("rapid/sound_length.py", "complete", ""),
 180: ("gen/sound_length.py; gen/gen_end.py", "complete", ""),
 181: ("soundtracks/mp3_blocks.py; soundtracks/mp3_before.py", "in part", "One noise of season 15, RESQEN and FORM 2, which `mp3_blocks.py` does not pass or cannot test in this short form, and the five that are very likely. RAPID, FOLD, LIMIT, SQEN, LANYARD, FORM 0 and FORM 1 pass if they are named to it"),
 182: ("retio/retio_record.py", "complete", ""),
 183: ("love/mp3_blocks.py; love/love_two_sounds.py", "in part", "That it is music. This is a judgment by ear"),
 184: ("love/love_two_sounds.py", "complete", ""),
 185: ("loyal/value_clock.py", "in part", "The comparison with the recording, whose public preview is not offered here. For the speed: that there are two steps for each value of a sound of 44,100 a second. The same factor, 12.10594, was measured by mnat from the music against a recording that is not offered here"),
 186: ("run/run_chords.py", "complete", ""),
 187: ("coef/coef_steps.py", "complete", ""),
 188: ("quot/quot_text.py; dual/dual_sentence.py; poem/read_poem.py; clean/clean_words.py; cullet/cullet_sound.py; holdout/solve_holdout.py; hull/hull_file.py~The sound; belt/belt_files.py; brine/brine_libraries.py; locus/locus_library.py~LOCUS 3; lock-sound/lock_doom3.py; broad/broad_files.py~agcore; golden/golden_log.py; slim/vox_tone.py; brill-49999/same_file_as_150399.py; season-15-files/fire_effect.py; relock/relock_tones.py; form/form_pictures.py", "in part", "⊕BROTHER and ⊕RATE. For RELOCK the program shows signs of a file and not the file. The programs show that the others are files or texts, and do not name every file"),
 189: ("locus/locus_table.py", "in part", "The search of 579 soundtracks. The program shows the table itself"),
 190: ("season-15-files/number_formats.py; season-15-files/gsm_same_file.py; @harvest-sound#repeating-the-measurements|harvest_vox.py|70 s|The files read as VOX; slim/vox_tone.py; locus/locus_dither.py", "other file", "The list of formats, which every copy of Audacity shows under File, Import, Raw Data"),
 191: ("brine/upper_edge.py", "in part", "The fire effect of season 15 and the Hearthstone program in LOCK, whose edges were measured with the known files"),
 192: ("neo/piece_joins.py", "in part", "GOLDEN, and the settings: the tempo of NEO lowered by 93.29% and the pitch of GOLDEN raised by 20.10 semitones"),
 193: ("lock-sound/lock_hearthstone.py; lock-sound/lock_doom3.py; @repeat#an-icon-from-sound|lock_icon.py|1 s|The emblem in nine sizes, drawn from the sound alone", "other file", "Needs Hearthstone.exe, put together from four archives of the game's publisher, and DOOM3.exe, from the free patch 1.3.1 of the other game, neither of which is offered here"),
 194: ("lock-sound/lock_hearthstone.py; lock-sound/lock_doom3.py; lock-sound/lock_shares.py", "other file", "29 places in Doom 3: `lock_shares.py` cuts its forty pieces at other seconds and finds 28"),
 195: ("@repeat#an-icon-from-sound|lock_icon.py|1 s|The emblem in nine sizes, row length 256 at 0.90", "in part", "The colors, and the pictures of Doom 3"),
 196: ("lock-sound/lock_doom3.py; lock-sound/lock_letters.py", "other file", "Needs DOOM3.exe from the publisher's free patch 1.3.1, which is not offered here"),
 197: ("lock-sound/lock_right_silences.py", "in part", "That the file is GSM, and that each silence is one piece at the lowest height, held until the next valid one. The length of a block is given to the program"),
 198: ("locus/locus_library.py~LOCUS 3; locus/locus_library.py~LOCUS 0; locus/distinct_sounds.py", "other file", "Needs libcef.dll from the server of Unreal Tournament, a ZIP file of 1.4 GB on Epic Games' own server, which is not offered here"),
 199: ("locus/locus_library.py~LOCUS 2", "in part", "The icons and sounds themselves. The program shows that LOCUS 2 plays the launcher; LOCUS 6 and the game program are not covered"),
 200: ("locus/locus_library.py~LOCUS 2", "in part", "The description file and the game program. The publisher's update holds only compressed copies, which could not be unpacked completely"),
 201: ("locus/locus_dither.py", "in part", "The three soundtracks of the game, and all values behind the first 1,500 of each block"),
 202: ("brine/brine_libraries.py; brine/brine_shares.py", "other file", "Needs Qt5WebKit.dll from the installer of Shotcut 16.05 and libcef.dll from the plug-in BLUI 2.0, neither of which is offered here"),
 203: ("broad/broad_files.py; broad/broad_icons.py", "in part", "The share of 64.8%. The programs find four files of Silverlight at the places of the map, agcore.dll at 19 of 40 even distances, and both icons"),
 204: ("broad/broad_rows.py", "in part", "The search that found the places. It went through the whole sound and was tuned on known files. The program tests 29 of the 74 places"),
 205: ("golden/golden_log.py", "in part", "The version of Windows and the date. The program shows the kind of file and both names"),
 206: ("@harvest-sound#the-slowest-layer|harvest_slow_short.py|61 s|The slowest layer; @harvest-sound#repeating-the-measurements|harvest_vox.py|70 s|The number format VOX", "complete", ""),
 207: ("@harvest-sound#repeating-the-measurements|harvest_vox.py|70 s|The shapes, measured and calculated from a tone of 200 Hz", "complete", ""),
 208: ("slim/vox_tone.py", "in part", "That no other of 581 soundtracks is a file of this kind. `vox_tone.py` tests any video that is named to it"),
 209: ("season-15-files/fire_effect.py; season-15-files/jpeg_labels.py; season-15-files/jpeg_rows.py; season-15-files/same_picture.py; season-15-files/gsm_same_file.py; season-15-files/engine_name.py; season-15-files/number_formats.py", "complete", "For the five further Unreal files the programs show rows of names in the engine's form, and not which files they are. The other five noises are not among the 14"),
 210: ("", "open", "The kinds rest on the lengths and rows of names in five blurred files, laid on the name tables of 5,336 public files of other makers, which are not offered here"),
 211: ("season-15-files/gsm_same_file.py", "complete", ""),
 212: ("season-15-files/engine_name.py", "complete", ""),
 213: ("hull/hull_file.py~The sound", "complete", ""),
 214: ("", "open", "The comparison needs the project of the tutorial and 200 Blueprints of other makers, which are not offered here. That HULL and ♐150399 play one file is shown by `hull_file.py`"),
 215: ("hull/hull_file.py~The sound", "in part", "The name \"LPaddle Speed\" and the two pairs of numbers"),
 216: ("hull/hull_file.py~Both; hull/hull_overlap.py", "in part", "The version, which rests on a comparison with public files of each version of the engine"),
 217: ("hull/hull_file.py~Both; brill-49999/same_file_as_150399.py", "in part", "That the file is the left paddle, and that the maker had it"),
 218: ("brill-49999/same_file_as_150399.py", "in part", "The second file. It was not found; that it is an Unreal package rests on its tables, which longer programs in analysis/brill49999-package read"),
 219: ("brill-49999/jfxwebkit.py", "other file", "Needs jfxwebkit.dll from Java 8 update 66, which is in Oracle's archive and is not offered here"),
 220: ("brill-49999/blocks.py; brill-49999/jfxwebkit.py", "in part", "How the order was found. `blocks.py` tests the published order and does not search for it. In 153 blocks something else may sound"),
 221: ("", "open", "`jfxwebkit.py` shows the library on the right side. On the left it lies far beneath a loud, filtered sound: single pieces reach a likeness of 0.12 at most, so only the longer programs, which add up many blocks, show it"),
 222: ("holdout/holdout_unreal.py", "in part", "The name AddMovementInput. It appears only after the numbers of the inner layer are solved from averaged noises, in several long steps in analysis/holdout-source"),
 223: ("belt/belt_files.py", "complete", ""),
 224: ("belt/belt_files.py", "in part", "The numbers of the boxes. They were read by averaging many repeats of a sound and compared with the indexes of 1,387 public Blueprints, which are not offered in one place"),
 225: ("", "open", "The letters of both names were judged against thousands of other words. No short program repeats it"),
 226: ("belt/belt_samples.py; belt/belt_files.py", "in part", "The other samples, and the map. The search laid short pieces of the sounds on 5.9 billion bytes of files"),
 227: ("form/form_pictures.py", "in part", "The two earlier animations, of 34 and 46 pictures, and the landscapes"),
 228: ("form/form_pictures.py", "complete", ""),
 234: ("delock/same_record.py; redloc/same_record.py", "complete", "The records of the Velvetone Dance Orchestra and Paul Whiteman are not in the commands. The program takes either in place of the control"),
 235: ("max-tend/spelled_words.py", "complete", ""),
 236: ("delock/spelled_words.py", "complete", ""),
 237: ("lock/spelled_words.py; redloc/spelled_words.py; nameless/spelled_words.py", "complete", ""),
 238: ("brill/brill_picture.py; brill-49999/brill_dots.py; brine/brill_dots.py; april-10/april_colors.py", "in part", "The colors of NIL and N* BRILL, and those of 15 of the 16 BRINE videos. Longer programs compare them, as the page of the family says"),
 239: ("lock/picture_size.py; relock/picture_size.py", "in part", "The comparison of the two videos frame by frame, and that the dots differ. The programs show that both pictures have the same size and lack the same number of pixels"),
}
# rows added on 25 December 2026 by this work; without them the chain was open
NEW = ("same_record.py", "april_colors.py", "page_code.py", "delock_slide.py", "breadth_width.py", "round_seven.py", "brine_parts.py", "relock_breaks.py", "relock_tones.py", "recover_rounds.py", "jpeg_rows.py", "same_picture.py", "point_letters.py", "lines_settle.py", "count_tweets_later.py", "repeated_frames.py", "scattered_signs.py", "rows_and_grid.py", "two_directions.py", "same_piece.py", "known_repeat.py", "belt_order.py", "per_clock.py", "wingset_values.py", "gen_end.py", "lock_shares.py", "lock_letters.py", "distinct_sounds.py", "hull_overlap.py", "picture_size.py", "copied_parts.py", "marks_of_harvest.py", "frame_rhythm.py", "sound_loop.py", "sound_length.py", "dual_in_golden.py", "same_sound.py", "same_streams.py", "sqen_halves.py", "lock_hearthstone.py", "locus_copies.py", "nil/one_recording.py", "clean_lists.py", "count_lost.py", "voice_in_video.py", "brill_dots.py", "golden_of_2022.py", "stray_dots.py", "which_copy.py", "bring_picture.py", "posting_waits.py", "depth_again.py", "one_source.py", "stated_sizes.py", "speed_rule.py", "row_length.py", "slanted_lines.py", "turned_copy.py", "art_line.py", "enlarged.py", "missing_repeats.py", "golden_parts.py", "tiny_text.py", "upright_tile.py", "older_colours.py", "lock_dots.py", "bar_rows.py", "lanyard_cycle.py", "recover_parts.py", "point_end.py", "flat_count.py", "box_order_videos.py", "fond_surface.py", "fond_xor.py", "bar_colours.py", "two_kinds.py", "first_frames.py", "fend_layer.py", "dark_bands.py", "tint_after_turn.py", "love_two_sounds.py", "limit_repeat.py", "upside_down_echo.py", "crimp_pauses.py", "wingset_beat.py", "one_pulse.py", "same_recordings.py", "jalvinsach/two_sounds.py", "value_clock.py", "dual_noise.py", "revi_sides.py", "lone_handshake.py", "brine_under_hiss.py", "relock_silences.py", "locus_table.py", "locus_dither.py", "locus_library.py~LOCUS 2", "locus_library.py~LOCUS 0", "holdout_order.py", "season_21.py", "redloc_delock.py", "port_end.py", "recover_tones.py", "gsm_same_file.py", "engine_name.py", "same_file_as_150399.py", "jfxwebkit.py", "mp3_before.py", "one_filter.py", "mp3_blocks.py", "lock_beneath.py", "retio_record.py", "belt_factor.py", "number_formats.py", "golden_log.py", "form_pictures.py", "holdout_unreal.py", "blocks.py", "run_chords.py", "coef_steps.py", "vox_tone.py", "upper_edge.py", "piece_joins.py", "broad_rows.py", "lock_right_silences.py", "dual_mirror.py", "dual_layers.py", "hidden_dots.py", "count_corrections.py")

def plain(s):
    s = re.sub(r"\[\[([^]|]*)\|([^]]*)\]\]", r"\2", s); s = re.sub(r"\[\[([^]]*)\]\]", r"\1", s)
    return re.sub(r"\s+", " ", re.sub(r"\[([^]]*)\]\([^)]*\)|\*\*|`", lambda m: m[1] or "", html.unescape(s))).strip()

def why_open(g):
    need, programs = g["needed_besides"], [p.strip() for p in g["programs"].split(";") if p.strip()]
    if not programs: return "No program is named for it", 15
    if "torch" in need: return "Its programs need a speech or picture model and run only in the project's folder", 15
    if "saved arrays" in need: return "Its programs begin with saved arrays and not with the videos", 8
    if "composites" in need: return "Its programs begin with files of colors, one for each frame, and not with the videos", 5
    return "Its programs run only in the project's folder. No short program begins with the public files", 5

old = {r["finding_number"]: r for r in csv.DictReader(open(ROOT / "analysis/readable-checks/gaps.tsv", encoding="utf-8"), delimiter="\t", quoting=3)}
rows, seen = [], set()
for page in ("findings", "findings-pictures", "findings-sound"):
    on, subject = False, ""
    for line in (ROOT / f"wiki/pages/research/{page}.md").read_text(encoding="utf-8").split("\n"):
        if m := re.search(r"<summary>(.*?)(?:: \d+ findings.*)?</summary>", line): subject = re.sub(r"<[^>]+>", "", m[1])
        if line.startswith("| Finding |"): on = True; continue
        if not line.startswith("|"): on = False
        if on and not line.startswith("| ---"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|(?![^\[]*\]\])", line.strip().strip("|"))]
            text = plain(cells[0]); score = lambda n: len(set(re.findall(r"\w+", text.lower())) & set(re.findall(r"\w+", plain(old[n]["finding"]).lower()))) / max(1, len(set(re.findall(r"\w+", text.lower())) | set(re.findall(r"\w+", plain(old[n]["finding"]).lower()))))
            near = max(old, key=score)
            if score(near) < .5: print("NEW FINDING, not in gaps.tsv:", page, text[:100]); near = ""
            seen.add(near)
            if not re.search("proven|very likely", cells[1], re.I): continue
            g = old.get(near) or {"test_entry": "", "programs": "", "needed_besides": "", "input_files": ""}
            steps, state, missing = C.get(int(near) if near else 0, ("", "open", "")); minutes = {"in part": "5"}.get(state, "")
            if state == "open": reason, minutes = why_open(g); missing = missing or reason
            olds = [s for s in steps.split("; ") if s and not any(x in s for x in NEW)]
            before = state if steps and (len(olds) == len(steps.split("; ")) or state == "in part" and olds) else "in part" if olds else "open"
            rows.append(dict(number=near, page=page, subject=subject, claim=text, degree=plain(cells[1]), steps=steps, state_before=before, state=state, missing=missing, minutes=minutes, test=g["test_entry"], long_programs=g["programs"], inputs=g["input_files"]))
if lost := [n for n in old if n not in seen and n.isdigit()]: print("in gaps.tsv, no longer on the pages:", lost)
with open(ROOT / "analysis/proof-chains/claims.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, rows[0], delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), "claims; before", dict(Counter(r["state_before"] for r in rows)), "now", dict(Counter(r["state"] for r in rows)))
if unused := [n for n in C if str(n) not in {r["number"] for r in rows}]: print("chains without a claim:", unused)
