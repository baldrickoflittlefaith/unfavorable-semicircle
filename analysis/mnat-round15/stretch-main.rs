// Calls mnat's own function ufsc::verify::stretch::restore on a file of 32-bit samples and writes the longest restored section.
// Built in a folder outside the project, with mnat's repository (commit 61aed88) as a path dependency named "ufsc".
use std::{env, fs};
fn main() {
    let a: Vec<String> = env::args().collect();
    let pcm: Vec<f32> = fs::read(&a[1]).unwrap().chunks_exact(4).map(|b| f32::from_le_bytes([b[0], b[1], b[2], b[3]])).collect();
    match ufsc::verify::stretch::restore(&pcm, a[3].parse().unwrap()) {
        Ok(r) => {
            println!("{:.4} {:.4} {:.4} {}", r.period, r.hop, r.overlap_error, r.sections.len());
            let s = r.sections.iter().max_by_key(|s| s.len()).cloned().unwrap_or_default();
            fs::write(&a[2], s.iter().flat_map(|x| x.to_le_bytes()).collect::<Vec<u8>>()).unwrap();
        }
        Err(e) => println!("failed: {e}"),
    }
}
