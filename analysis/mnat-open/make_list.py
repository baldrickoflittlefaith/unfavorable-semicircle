"""python3 -B analysis/mnat-open/make_list.py : writes list.tsv, one line for each of the 718 entries of mnat's repository (commit 61aed88), with mnat's own grade, our place, whether we agree, and the effect on our lists. Judgments are those of rounds 11 to 19; EFFECT was written by hand on December 25, 2026."""
import csv,json,sys
sys.path.insert(0,'analysis/mnat-open')
import merge
F={x['id']:x for x in map(json.loads,open('sources/mnat-github/repo/findings/findings.jsonl'))}
q=lambda e,*n:{f'question-{i}':e for i in n}
S='closed here: the answer stands on the page of the subject'
T='closed here in part: see section 2 of the proposals and the page of the subject'
E={}
for d in (
 q(S,26,45,59,65,90,97,105,123,124,126,136,138), q(T,63,72,81,82,99,187),
 q('new row or change proposed: P4 (STEM)',165), q('new row proposed: S6 (574016)',20), q('new row proposed: P2 (FOLD)',112,113),
 q('new row proposed: S4 (BELT)',12), q('new row proposed: S5 (MOTH)',146), q('new row proposed: P1 (RAPID)',151,152),
 q('change and new row proposed: S1, S2 (DIAGONAL)',106), q('new row proposed: S7 (LOYAL)',9), q('change proposed: P5 (CULLET)',4,5),
 q('change proposed: 1a (CREM)',101), q('change proposed: 1b (DEPTH)',25), q('change proposed: 1c (LIMIT)',133), q('change proposed: S8 (LOCK)',51),
 q('change proposed: S9 (HULL)',125), q('change proposed: S10 (BROAD)',93), q('change proposed: S11 (BRINE)',86), q('change proposed: S12 (LOCUS)',135),
 q('change proposed: S14 (RETIO)',159), q('change proposed: P3 (HARVEST)',120), q('change proposed: P6 (BREADTH)',80), q('change proposed: P7 (BROTHER)',96),
 q('change proposed: S15 (JALVINSACH)',128), q('dead end proposed: S18 (BRINE)',87), q('change proposed: S1 (five heights)',158,168),
 q('left out: the wiki does not identify people',29,39,174,176,178)): E.update(d)
E.update({'crem_speaks_lines_of_the_fend_poem':'change proposed: 1a','depth_clips_run_on_in_brine':'change proposed: 1b','yt2_limit_full_webm_four_act_paulstretch_and_comb':'change proposed: 1c; dead end S19',
 'rapid_text_claim_is_dilation_artifact_and_no_speech':'change proposed: 1d','rapid_bar_raw_color_bytes':'new row proposed: P1','rapid_bar_rows_0_22_line_step_55':'new row proposed: P1',
 'rapid_bar_not_three_equal_static_columns':'new row proposed: P1','rapid_left_bar_not_tested_palettes_or_stretch':'new row proposed: P1','fold_rhythm_of_34_6_frames':'new row proposed: P2',
 'harvest_nrcan_toporama_rejected_exact_product_open':'change proposed: P3','harvest_noise_patch_10px_mask_spill':'change proposed: P3','stem_cluster_b_remesh_order':'change proposed: P4',
 'ot_cullet_full_mesh_topology_base_cage_and_uv_sphere':'change proposed: P5','breadth_strip_project_picture_search_inconclusive':'change proposed: P6','yt2_brother_drawing_not_tested_1343_templates':'change proposed: P7',
 'wingset_blinks_not_morse_and_limit_comb_not_morse':'dead ends proposed: P9, S19','diagonal_not_moth_mesh_or_spread_wing_moth':'dead end proposed: P10','brother_not_open_make_seamless_filter':'dead end proposed: P11',
 'point_not_shown_to_match_dual':'dead end proposed: P12','fond_not_in_112_blender_radial_builds':'dead end proposed: P13','diagonal_sound_may_be_stretched':'change and new row proposed: S1, S2; older test to rerun: S22',
 's15_61460_and_8338_sample_periodicities':'new row proposed: S3','s15_61460_phase_locked_32_stereo_sample_pattern':'new row proposed: S3','s15_61460_and_47051_not_mpeg_layer1_or_2_non_audio_decoder':'new row proposed: S3',
 'tw_574016_is_jalvinsach_opening':'new row proposed: S6','loyal_is_the_fairy_tail_duet':'new row proposed: S7','lock_right_not_in_3857_files_ge_26kb':'change proposed: S8','lock_right_not_in_395_public_205_220kb_tables_fonts':'change proposed: S8',
 'lock_right_opus_dc_reject_inversion_and_gsm_lock':'change proposed: S8; contradiction on the size','hull_not_in_4295_public_ue46_47_blueprints':'change proposed: S9','broad_os_cores_and_av_crosslink_null':'change proposed: S10','broad_defender_mpengine_refuted':'change proposed: S10',
 'brine_no_joint_host_in_59_nested_packages':'change proposed: S11','locus_libcef_not_in_11_open_2016_epic_launcher_installers':'change proposed: S12','golden_evtx_10586_build_and_providers':'change proposed: S13; contradiction on the date',
 'retio_patricola_away_down_east':'change proposed: S14','jalvinsach_sound_contains_a_loop':'change proposed: S15','archive_510k_midi_and_cbir_stock_photo_null':'dead end proposed: S17','brine_missing_piece_not_found':'dead end proposed: S18',
 'no_sound_describes_another_videos_picture':'dead end proposed: S20','yt3_gen_no_simple_ratios_or_even_ladder':'dead end proposed: S21','archive_prng_and_classical_crypto_sweep_null':'on hold','archive_prng_and_classical_crypto_sweep_null/42':'on hold',
 's15_glitches_are_unreal_packages':'contradiction, settled here','form_sound_clocked_at_11025':'contradiction, settled here','yt3_cfo_bowtie_and_diff_bt709_neo_pan_null':'contradiction, settled here','yt1_og_polar_spiral_and_jun12_mic_thumps_refuted':'contradiction, settled here for the knocks'})
A={'already ours':'agrees or held before (rounds 11 to 19); differences are in the last column','confirmed':'agrees','used':'agrees (used)','refuted':'differs','checked in part':'agrees in part','no statement to test':'no statement','not testable with the files held':'not tested (files not held)','worth testing, not done':'not tested',
 'confirmed within limits':'agrees within limits','confirmed for the bar':'agrees in part','confirmed in part, one part refuted':'differs in part'}
D={'crem_speaks_lines_of_the_fend_poem':'differs on line 13','depth_clips_run_on_in_brine':'differs on speech and on the cut at 506 Hz','yt2_limit_full_webm_four_act_paulstretch_and_comb':'differs on the program','golden_evtx_10586_build_and_providers':'differs on the date',
 'lock_right_opus_dc_reject_inversion_and_gsm_lock':'differs on the size of the file','rapid_text_claim_is_dilation_artifact_and_no_speech':'differs on speech','diagonal_and_moth_title_swap':'agrees that the link does not hold','node_burst4_and_port_organ_tail':'agrees that the link does not hold'}
c=lambda s:' '.join(str(s).split()); miss=[k for k in (*E,*D) if k not in merge.by]; assert not miss,miss
with open('analysis/mnat-open/list.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,escapechar='\\')
    w.writerow('item kind statement mnat_status our_place our_state agreement effect_on_our_lists note'.split())
    for r in merge.rows:
        i=r['id']; b=F.get(i.split('/')[0]); k=r['kind']
        st='open' if 'question' in k else f"{b['tier']}, {b['status']}" if b else ''
        if i in D: ag=D[i]
        elif 'question' in k: ag='closed here' if E.get(i)==S else 'closed here in part' if E.get(i)==T else 'not compared (left out)' if E.get(i,'').startswith('left out') else {'worth testing, not done':'open at mnat, not tested here','not testable with the files held':'open at mnat, not testable here','checked in part':'answered in part here'}.get(r['state'],'our page treats the question')
        else: ag=A[r['state']]
        w.writerow([i,k,c(r['text']),st,c(r['where_here']),r['state'],ag,E.get(i,'none'),c('; '.join([r['note'],*r['notes'],r.get('partly','')])).strip('; ')])
