from datasets import load_dataset
print("Downloading dataset...")
ds = load_dataset("sidfeels/visually-impaired-llm-assistance-dataset")
ds.save_to_disk("./dataset")
print("Dataset saved to ./dataset")