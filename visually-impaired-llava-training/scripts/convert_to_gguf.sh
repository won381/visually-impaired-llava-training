#!/bin/bash
echo "Converting merged model → GGUF"
git clone https://github.com/ggerganov/llama.cpp || true
python llama.cpp/convert.py     --model_path ./merged_model     --outfile ./llava.gguf     --format gguf     --quantize q4_0
echo "Saved llava.gguf" 