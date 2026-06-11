from transformers import pipeline

summarizer = pipeline("summarization")

print(summarizer(" Artificial intelligence is transforming industries worldwide. It helps automate processes. Companies are investing heavily in AI. It is used in healthcare, finance, and transportation. However, it also creates job displacement concerns. Governments are creating regulations. AI continues to evolve rapidly."))