"""Tests whether the voice in CREM reads lines 7 to 12 of the poem in their order. Written to be
read.

    python3 crem_order.py VIDEO        VIDEO is CREM from the Internet Archive (WebM or MP4)

WHY NOT BY EAR. The speech is too distorted to be written down. But a program for recognizing
speech can also be given a sound and a text, and then returns how probable that text is for that
sound. Two texts can be compared in this way.

HOW. The six lines are put into 100 wrong orders. All texts then have the same words, so the
program cannot prefer one because of its words. If the voice reads the lines in their order, the
right order fits the sound better than the wrong ones.

CONTROL. The program might prefer the right order as better English, whatever is said. So the
same 101 texts are also tested on the first 19.5 seconds, where other words are spoken. There
the right order should not stand out.

EXPECTED. From 19.5 s on none of 100 wrong orders fits as well as the right one. From 0 to 19.5 s
about 25 of 100 do. The last digits differ from computer to computer.

WHAT IT DOES NOT SHOW. That these words are spoken, rather than others of the same rhythm: this
rests on longer tests, which the page on CREM describes, and on listening. Nothing here concerns
lines 1 to 6 or a line 13.

NEEDS. Python 3, numpy, ffmpeg, and the packages torch and transformers. The first run DOWNLOADS
the speech program Whisper large-v3 (3 GB) from huggingface.co. It needs 8 GB of memory, and on a
computer without a graphics card about 20 minutes. This program is the exception among the
checks: no smaller tool can read this voice. A warning about "torch_dtype" can be ignored.
"""
import os
import random
import shutil
import subprocess
import sys

import numpy as np

LINES = ["a day in a drop is an ocean in a monsoon",
         "to generate clouds a storm becomes frightened",
         "a synchronized system is well distilled",
         "while truth is carefully allocated",
         "such is a message of a simple thing",
         "a source of lost ancient wishes"]
# name, first second, length in seconds
TESTS = [("The voice from 19.5 to 40.7 s", 19.5, 21.2),
         ("CONTROL, the voice from 0 to 19.5 s", 0, 19.5)]
MODEL = "openai/whisper-large-v3"
SAMPLES_A_SECOND = 16000                  # what Whisper expects
WRONG_ORDERS = 100


def read_sound(video, start, length):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-t", str(length),
               "-i", video, "-ac", "1", "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    sound = np.frombuffer(result.stdout, np.float32)
    return sound / np.abs(sound).max() * 0.7        # every sound is made equally loud


def make_wrong_orders():
    chance = random.Random(1)
    orders = set()
    while len(orders) < WRONG_ORDERS:
        order = tuple(chance.sample(LINES, len(LINES)))
        if order != tuple(LINES):
            orders.add(order)
    return sorted(orders)


class Listener:
    """Whisper, used only to say how probable a given text is for a given sound."""

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.precision = torch.float16 if self.device == "cuda" else torch.float32
        self.reader = WhisperProcessor.from_pretrained(MODEL)
        self.model = WhisperForConditionalGeneration.from_pretrained(
            MODEL, torch_dtype=self.precision).to(self.device).eval()
        # Whisper begins every text with these marks: English, written down as spoken, no times
        self.opening = self.reader.tokenizer.convert_tokens_to_ids(
            ["<|startoftranscript|>", "<|en|>", "<|transcribe|>", "<|notimestamps|>"])

    def hear(self, sound):
        """Whisper's inner description of the sound. It is calculated once for all texts."""
        features = self.reader(sound, sampling_rate=SAMPLES_A_SECOND, return_tensors="pt")
        with torch.inference_mode():
            return self.model.model.encoder(
                features.input_features.to(self.device, self.precision))

    def score(self, heard, lines):
        """
        Whisper goes through the text from piece to piece (a piece is a word or a part of one)
        and says how probable each next piece is, given the sound and the text before it. The
        logarithms of these probabilities are added. Nearer to zero is better.
        """
        text = " " + " ".join(lines)
        pieces = self.reader.tokenizer(text, add_special_tokens=False).input_ids
        whole = torch.tensor([self.opening + pieces], device=self.device)
        with torch.inference_mode():
            guesses = self.model(encoder_outputs=heard, decoder_input_ids=whole).logits[0]
        chances = guesses.float().log_softmax(dim=-1)
        first = len(self.opening)
        # the guess for a piece stands at the place before it
        return sum(chances[first + i - 1, piece].item() for i, piece in enumerate(pieces))


def main(video):
    listener = Listener()
    wrong_orders = make_wrong_orders()
    for name, start, length in TESTS:
        heard = listener.hear(read_sound(video, start, length))
        right = listener.score(heard, LINES)
        wrong = [listener.score(heard, order) for order in wrong_orders]
        as_good = sum(score >= right for score in wrong)
        print(name)
        print(f"   the right order scores {right:.1f}; wrong orders at best {max(wrong):.1f}, "
              f"on average {np.mean(wrong):.1f}")
        print(f"   wrong orders that fit as well as the right one: {as_good} of {len(wrong)}",
              flush=True)
    print("\nOnly the first of the two counts should be 0 or nearly 0. If both were, the"
          "\nprogram would prefer the right order whatever is said, and the test would be void.")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    if not os.path.isfile(sys.argv[1]):
        sys.exit(f"There is no file {sys.argv[1]!r}. Run the program without a file for help.")
    try:
        import torch
        from transformers import WhisperForConditionalGeneration, WhisperProcessor
    except ImportError:
        sys.exit("This program needs two more packages: python3 -m pip install torch transformers")
    main(sys.argv[1])
