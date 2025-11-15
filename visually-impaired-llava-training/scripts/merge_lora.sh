#!/bin/bash
echo "Merging LoRA into base model..."
python llava/scripts/merge_lora.py     --base_model ./llava-base     --lora_model ./lora_out     --output_dir ./merged_model
echo "Merged model saved at ./merged_model" 