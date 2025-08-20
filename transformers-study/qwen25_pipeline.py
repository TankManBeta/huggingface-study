# Use a pipeline as a high-level helper
from transformers import pipeline

pipeline = pipeline(task="text-generation", model="Qwen/Qwen2.5-1.5B")
response = pipeline("the secret to baking a really good cake is ")
print(response)