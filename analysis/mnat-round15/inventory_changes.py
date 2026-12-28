"""Verdicts of this round for the entries "worth testing, not done". Writes inventory-changes.tsv.   python3 -B analysis/mnat-round15/inventory_changes.py    (from the project folder)"""
import csv
S={}
for f,k in(("analysis/mnat-round11/inventory.tsv","id"),): S={r[k]:r["state"] for r in csv.DictReader(open(f),delimiter="\t",quoting=csv.QUOTE_NONE)}
for r in csv.DictReader(open("analysis/mnat-round14/inventory-changes.tsv"),delimiter="\t",quoting=csv.QUOTE_NONE): S[r["entry"]]=r["new state"]
open_=[k for k,v in S.items() if v=="worth testing, not done"]; print(len(open_),"open before this round"); P,C,O,N="checked in part","confirmed","already ours","no statement to test"; V={}
def v(state,where,note,*keys):
    for k in keys:
        m=[i for i in S if i==k or i.startswith(k)]; assert len(m)==1,(k,m); V[m[0]]=(state,where,note)
v(C,"round 15, test 1","no shared piece of radius 50 levels, both directions; 29 of 30 known cases recognised; two halves without a common piece not excluded","point_not_shown_to_match_dual")
v(C,"round 15, test 8","no byte outside the container in the WebM and MP4 held; the third copy of mnat is not held","crem_vlc_tail_overhang_refuted")
v(C,"round 15, test 8","MOTH's sheet tilts by 42.55 degrees; DIAGONAL fills a slanted square to .915 at best, MOTH to .998","diagonal_not_moth_mesh_or_spread_wing_moth")
v(P,"round 15, test 5","no text in the bits of any quarter; the tone of 1,066 Hz not tested","loyal_tl_bitplanes_and_1066hz_refuted")
v(P,"round 15, test 3","the bars' trace in the marks is compression (upper row 5.26, lower row 0.03); but the marks are drawn, and a link between them remains without a cause","sn_belt_lower_strip_is_compression_bleed")
v(P,"round 15, tests 2 and 3","no letter recognised, but only a very strong one would have been; marks undecided","sn_rate_serif_glyph_and_lower_strip_refuted")
v(O,"round 15, test 8d","the sound is read whole, the text's wave misses it by 0.54 of a step","misc_series_audio_text_and_clock_hypotheses_refuted/6")
v(C,"round 15, test 7","BT.709 impossible in 3.42% of frames, BT.601 in none; no picture by either","misc_series_audio_text_and_clock_hypotheses_refuted/8")
v(C,"round 15, test 8","all sounds of the series are equally long (180.0 and 370.45 s)","global_430hz_tuning_and_phantom_titles_refuted/19")
v(C,"round 15, test 4","LOCK puts out nothing in eight ways","lock_voyager_twirl_morse_piet_and_direct_text_refuted/51")
v(P,"round 15, test 7","FOLD confirmed; full range for RETIO and RECOVER not supported: a narrow-range control shows the same drop, and RECOVER's pure colours fit the narrow range","bt709_bt601_matrix_and_full_range_pc_decode_traps/56")
v(N,"round 15, test 9","corrects only mnat's own mask for a comparison of satellite pictures","harvest_noise_patch_10px_mask_spill")
v(C,"round 15, test 11","no shared piece: FOND in FEND 0.007, unrelated up to 0.211, 9 of 10 known cases (0.206 to 0.443) above all of them; mnat had it inconclusive, leaning no","fond_3d_shape_not_fend_whole_height_sheet")
v(P,"round 15, test 6","three runs, 7 of 40 planted links found at best: undecided, mnat's null neither confirmed nor refuted","no_sound_describes_another_videos_picture")
rest=[k for k in open_ if k not in V]; print(len([k for k in V if k in open_]),"changed,",len(rest),"left:",rest)
with open("analysis/mnat-round15/inventory-changes.tsv","w") as f: f.write("entry\told state\tnew state\twhere\tnote\n"+"".join(f"{k}\t{S[k]}\t{a}\t{b}\t{c}\n" for k,(a,b,c) in V.items()))
