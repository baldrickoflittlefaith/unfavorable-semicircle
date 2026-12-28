"""Verdicts for every inventory row that was 'never looked at', and for rows touched in this round. Stops if a row has no verdict. Writes inventory-changes.tsv. Run: python3 -B inventory_changes.py"""
import csv
R = list(csv.DictReader(open("analysis/mnat-round11/inventory.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE)); S = {r["id"]: r["state"] for r in R}; V = {}
NT, NS, PART, OURS, YES, NO, OPEN = "not testable with the files held", "no statement to test", "checked in part", "already ours", "confirmed", "refuted", "worth testing, not done"
B = lambda n: {"misc": "misc_series_audio_text_and_clock_hypotheses_refuted", "tune": "global_430hz_tuning_and_phantom_titles_refuted", "snb": "sn_brother_2d_wrap_speech_and_audio_coincidences_refuted", "five": "yt2_recover_hull_lanyard_crimp_and_wingset_signal_anatomy", "side": "archive_container_mv_lsb_scope_and_unicode_null", "lock": "lock_voyager_twirl_morse_piet_and_direct_text_refuted"}[n.split("/")[0]] + "/" + n.split("/")[1]
def v(state, where, note, *ids):
    for i in ids: V[B(i) if i.split("/")[0] in ("misc", "tune", "snb", "five", "side", "lock") else i] = (state, where, note)
# settled in this round
v(YES, "round 14, test 1", "83 different two-channel sounds, 20 of 20 planted drawings recognised, none real", "side/38")
v(NO, "round 14, test 2", "both change near 12 s but 0.25 s apart: picture 11.90 s, second piece of sound 12.15 s", "five/26")
v(YES, "round 14, test 8", "WebM 861 of 861, MP4 843 of 857 lit frames inside the sound", "five/28")
v(PART, "round 14, test 7", "a wavering tone near 387 Hz, no regular comb; the count of 87 not reproduced", "yt2_limit_full_webm_four_act_paulstretch_and_comb/44", "question-134", "wingset_blinks_not_morse_and_limit_comb_not_morse")
v(YES, "round 14, test 3", "phaser confirmed: 24 stages, feedback one sample late, 0.997 rounds in 1,000 s; 16 of 16 calculated lines within 2%; turn at 361.8 s", "moth_lines_are_a_phaser_sweep/65", "moth_lines_are_a_phaser_sweep")
v(PART, "round 14, test 3", "answered in part: the slow wave starts at its top and its course is mirrored at 361.8 s, while the noise itself does not run backwards; how it was done is open", "question-146")
v(YES, "round 14, test 6; test-log-soundtracks: Are season 21's three tones a stretched piece of DELOCK?", "no direct copy, but both are stretched moments of DELOCK: see question-77", "stereo_is_not_direct_delock_excerpt")
v(OURS, "round 14, test 6; test-log-soundtracks: Are season 21's three tones a stretched piece of DELOCK?", "answered here in December: 480501 is a stretched piece at 10.88 s of DELOCK; 119659 has the same sound as 382728, 10.78 s", "question-77")
v(PART, "round 14, test 4", "REDLOC and DELOCK differ by 8.4 half tones where slowing gives 7.3: uncoupled confirmed; the reason is open", "question-154")
v(PART, "round 14, test 4", "no such drift between REDLOC and DELOCK (all pieces within 0.04 s to 262 s); it lies between the record and both videos, or in the figure 0.657", "question-155", "redloc_homesick_past_100s")
v(PART, "round 14, test 5", "equal nets; steps differ by ten times the error, bumps unrelated: no common sheet", "moth_and_fend_99_by_99_sheets")
v(PART, "round 14, test 9", "all 16 MP4 files hold 179.990 s of sound: the 10 ms are lacking in every file, not at chosen cuts; cause open", "question-89")
v(YES, "round 14, test 10", "in none of the 1,573 files searched", "tune/14")
v(YES, "round 14, test 10", "SLIM 4 and SINK in no list; RECAP is a viewer's video of 2016", "tune/15")
v(PART, "round 14", "MOTH 46, STOVE, ROAR, REDUCE, SLIM 4, SINK, RECAP yes; the tuning of 430.8 Hz no", "global_430hz_tuning_and_phantom_titles_refuted")
v(PART, "round 14", "containers and left against right yes; motion vectors no", "archive_container_mv_lsb_scope_and_unicode_null")
v(PART, "round 14", "RECOVER, LANYARD, CRIMP yes; HULL's joint jump no", "yt2_recover_hull_lanyard_crimp_and_wingset_signal_anatomy")
v(PART, "page nameless; analysis/mnat-round2/links/CHECKS.txt, T4c", "also not shown in the better order of the clips (rank 12 of 26)", "question-74")
v(OURS, "page second", "clip 2474 is missing from the picture and was probably online", "question-44")
v(NT, "page strand", "nothing of SECOND's first run is held", "question-47")
# known here under another name
v(OURS, "page belt", "belongs to question-13: the long recording very likely came first; rebuilding it whole failed there too", "belt_not_rebuilt_as_one_recording")
v(OURS, "page brother", "the reading is given on the page as withdrawn", "brother_dark_gap_is_not_shown_to_be_a_figure")
v(OURS, "page cullet", "CULLET's sound is a text played as bytes; BRILL has no such line of its own here", "cullet_60hz_and_brill_50hz_not_mains_hum", "tune/18")
v(OURS, "page love", "round 12: frames 73 to 435 show one scene, subject open", "love_holds_organized_pictures")
v(OURS, "page rate", "a loop of 17.60 s, that of BROTHER 16 slowed", "rate_is_not_one_loop_at_three_speeds")
v(OURS, "page point", "the order is that of Blender's Remesh", "tune/17")
v(OURS, "page wingset", "tried by tomasfra in 2016, by mnat in 2026; the 43 lengths are on the page", "five/29")
v(OURS, "page sound-searches; test-log-sound: Standard signals", "a detector for Morse was run on this sound", "lock/50")
v(OURS, "page lock-sound", "OpenSSL is part of the programs played", "lock/52")
v(OURS, "page original-series-seasons", "rows, not spirals, in the seasons that can be read", "yt1_og_polar_spiral_and_jun12_mic_thumps_refuted/61")
v(OURS, "page rapid; round 13, tests 15 and 20", "rows 23 to 45 and the blocks to row 419 looked at; contents open", "question-152")
v(OURS, "page port", "a judgment on a picture of another maker", "yt3_port_emblem")
v(OURS, "page locus", "sounds and icons of the program read from the video in round 11; the file is not held", "cnc3_launcher")
# not testable with what is held
v(NT, "page of the video", "needs files, programs or records that are not held", "brill_long_text_before_january_3_2014", "brine_missing_piece_not_found", "brine_no_joint_host_in_59_nested_packages", "broad_defender_mpengine_refuted", "broad_source_not_in_three_published_sets", "brother_not_open_make_seamless_filter", "cullet_bell_was_loop_cut", "fond_not_in_112_blender_radial_builds", "harvest_medical_scan_exclusion_refuted", "harvest_natural_earth_and_droplet_refuted",
  "hull_bp_lightstudio_hits_are_stock_boilerplate", "hull_not_in_4295_public_ue46_47_blueprints", "hull_not_in_466_open_epic_packages", "lock_right_29gb_17_corpora_null", "lock_right_not_in_3857_files_ge_26kb", "lock_right_not_in_395_public_205_220kb_tables_fonts", "locus_libcef_not_in_11_open_2016_epic_launcher_installers", "s15_unsolved_clips_not_in_12527_dense_scanned_files", "yt2_brother_drawing_not_tested_1343_templates", "question-5", "question-6", "question-37", "question-79", "cnc3_game", "fairy_tail_preview", "unity_player_4_6_5", "snb/23")
v(NT, "page of the video", "asks for a cause that the posted copy does not show", "question-36", "question-95", "question-98", "question-173", "question-181")
# open
v(OPEN, "page of the video", "a claim on detail or method; tells a reader little new", "broad_os_cores_and_av_crosslink_null", "crem_vlc_tail_overhang_refuted", "diagonal_not_moth_mesh_or_spread_wing_moth", "harvest_noise_patch_10px_mask_spill", "loyal_tl_bitplanes_and_1066hz_refuted", "node_picture_has_no_gapless_regular_grid", "node_picture_has_no_regular_gapped_grid", "opening_sound_no_sample_clock", "opus_gsm_detector_false_positive_warning", "point_corner_shifts_are_not_plain_random", "rapid_bar_not_three_equal_static_columns", "rapid_left_bar_not_tested_palettes_or_stretch",
  "s15_61460_and_47051_not_mpeg_layer1_or_2_non_audio_decoder", "sn_belt_lower_strip_is_compression_bleed", "snb/22", "misc/3", "misc/4", "misc/6", "misc/7", "misc/8", "misc/9", "misc/12", "side/34", "k10_anti_dedup_dot_generator_and_corner_codec_signatures/54", "bt709_bt601_matrix_and_full_range_pc_decode_traps/56", "tune/13", "tune/19", "question-12", "question-78", "lock/51")
v(OPEN, "page of the video", "inconclusive by mnat's own account", "no_sound_describes_another_videos_picture", "fond_3d_shape_not_fend_whole_height_sheet", "yt3_gen_no_simple_ratios_or_even_ladder", "question-183")
v(OPEN, "pages point and dual", "next candidate: are POINT and DUAL one object? Both models are held here", "point_not_shown_to_match_dual")
v(OPEN, "page sqen", "a test with readers", "sqen_scan_reading_refuted", "sn_rate_serif_glyph_and_lower_strip_refuted")
v(PART, "page sn-brother", "no speech found here either (11 sounds); the wrap and the tone of 2,430 Hz not looked at", "sn_brother_2d_wrap_speech_and_audio_coincidences_refuted")
v(OPEN, "page letters", "left aside: this project does not search for keys", "archive_prng_and_classical_crypto_sweep_null/42")
for r in R:
    if r["state"] == "never looked at" and r["id"] not in V and (r["kind"] in ("program file", "data file", "picture", "text") or r["id"].startswith(("src/", ".agents", "AGENTS"))): V[r["id"]] = (NS, "-", "handles files and output, or rules for programs")
bad = [i for i in V if i not in S]; miss = [i for i, s in S.items() if s == "never looked at" and i not in V]
print("unknown ids:", bad, "\nwithout verdict:", miss); assert not bad and not miss
with open("analysis/mnat-round14/inventory-changes.tsv", "w") as o:
    o.write("entry\told state\tnew state\twhere\tnote\n")
    for i, (a, b, c) in V.items(): o.write(f"{i}\t{S[i]}\t{a}\t{b}\t{c}\n")
import collections; n = collections.Counter(V[i][0] for i, s in S.items() if s == "never looked at"); print("never looked at:", sum(n.values()), dict(n)); print("rows changed in all:", len(V), "| old states:", dict(collections.Counter(S[i] for i in V)))
