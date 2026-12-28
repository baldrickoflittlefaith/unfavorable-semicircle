from huggingface_hub import snapshot_download as d
print(d("MIT/ast-finetuned-audioset-10-10-0.4593",allow_patterns=["*.json","*.safetensors"]))
print(d("openai/whisper-large-v3",allow_patterns=["*.json","model.safetensors","*.txt"]))
print(d("nvidia/parakeet-tdt-0.6b-v3",allow_patterns=["*.nemo"]))
