import json, os
os.makedirs("llava_data", exist_ok=True)
out_path = "llava_data/train.json"
input_file = "./dataset/train.jsonl"
print("Converting dataset → LLaVA format...")
output=[]
with open(input_file, "r", encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        output.append({
            "id": item.get("id","0"),
            "image": item["image"],
            "conversations": [
                {"from": "human", "value": item["question"]},
                {"from": "gpt",   "value": item["answer"]}
            ]
        })
json.dump(output, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Saved:", out_path)