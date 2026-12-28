"""order_test.py CREM.webm START LENGTH : does the sound fit lines 7 to 12 of the poem better in their order than in 100 wrong orders?"""
import random, subprocess, sys
import numpy as np, torch
from transformers import WhisperForConditionalGeneration, WhisperProcessor

LINES = ["a day in a drop is an ocean in a monsoon", "to generate clouds a storm becomes frightened",
         "a synchronized system is well distilled", "while truth is carefully allocated",
         "such is a message of a simple thing", "a source of lost ancient wishes"]
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", sys.argv[2], "-t", sys.argv[3], "-i", sys.argv[1],
                      "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
sound = np.frombuffer(raw, np.float32)
sound = sound / abs(sound).max() * 0.7

name = "openai/whisper-large-v3"
device = "cuda" if torch.cuda.is_available() else "cpu"
kind = torch.float16 if device == "cuda" else torch.float32
reader = WhisperProcessor.from_pretrained(name)
model = WhisperForConditionalGeneration.from_pretrained(name, dtype=kind).to(device).eval()
start = reader.tokenizer.convert_tokens_to_ids(["<|startoftranscript|>", "<|en|>", "<|transcribe|>", "<|notimestamps|>"])

@torch.inference_mode()
def score(lines):
    """log probability that the program gives to this text for this sound"""
    words = reader.tokenizer(" " + " ".join(lines), add_special_tokens=False).input_ids
    ids = torch.tensor([start + words + [reader.tokenizer.eos_token_id]], device=device)
    out = model(encoder_outputs=heard, decoder_input_ids=ids[:, :-1]).logits[0].float().log_softmax(-1)
    return out[range(3, ids.shape[1] - 1), ids[0, 4:]].sum().item()

features = reader(sound, sampling_rate=16000, return_tensors="pt").input_features.to(device, kind)
with torch.inference_mode():
    heard = model.model.encoder(features)
random.seed(1)
orders = set()
while len(orders) < 100:
    order = tuple(random.sample(LINES, 6))
    if order != tuple(LINES):
        orders.add(order)
right, wrong = score(LINES), sorted(map(score, sorted(orders)), reverse=True)
print(f"right order {right:.1f} | wrong orders: best {wrong[0]:.1f}, average {np.mean(wrong):.1f}")
print(f"wrong orders that score as well: {sum(w >= right for w in wrong)} of 100")
