from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

def summarize_text(text):

    text = text.strip()

    if len(text.split()) < 40:
        return text

    result = summarizer(
        text,
    max_length=80,
    min_length=30,
    do_sample=False,
    truncation=True,
    repetition_penalty=2.5,
    length_penalty=2.0,
    num_beams=5
    )

    return result[0]["summary_text"]