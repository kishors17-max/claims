import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


MODEL_NAME = "google/flan-t5-small"

_tokenizer = None
_model = None


def load_model():

    global _tokenizer
    global _model

    if _tokenizer is None or _model is None:

        print("")
        print("Loading ClaimEase AI model...")
        print("Using FLAN-T5-small.")
        print("")

        _tokenizer = AutoTokenizer.from_pretrained(
            MODEL_NAME
        )

        _model = AutoModelForSeq2SeqLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float32
        )

        _model.to("cpu")
        _model.eval()

        print("ClaimEase AI model loaded.")
        print("")

    return _tokenizer, _model


def generate_summary(claim):

    tokenizer, model = load_model()


    date = str(
        claim.get("date", "Not provided")
    )

    time = str(
        claim.get("time", "Not provided")
    )

    location = str(
        claim.get("location", "Not provided")
    )

    injury = str(
        claim.get("injury", "Not provided")
    )

    description = str(
        claim.get("description", "Not provided")
    )


    prompt = (
        "Write a short professional insurance claim summary. "
        "Use the following facts exactly. "
        "Do not invent information. "
        "Accident date: " + date + ". "
        "Accident time: " + time + ". "
        "Location: " + location + ". "
        "Injuries: " + injury + ". "
        "Incident description: " + description + ". "
        "Summary:"
    )


    print("")
    print("AI PROMPT:")
    print(prompt)
    print("")


    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=256
    )


    with torch.no_grad():

        output = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_new_tokens=80,
            min_new_tokens=10,
            num_beams=4,
            do_sample=False,
            early_stopping=True
        )


    summary = tokenizer.decode(
        output[0],
        skip_special_tokens=True
    ).strip()


    print("")
    print("RAW AI OUTPUT:")
    print(repr(summary))
    print("")


    # Safety fallback if the model returns empty output
    if not summary:

        summary = (
            "The claimant reported a vehicle accident "
            "on " + date +
            " at approximately " + time +
            " in " + location +
            ". The claimant reported injuries as: " +
            injury +
            ". The incident was described as: " +
            description +
            "."
        )


    return summary


def find_missing_information(claim):

    missing = []


    fields = {

        "Accident date":
            claim.get("date"),

        "Accident time":
            claim.get("time"),

        "Accident location":
            claim.get("location"),

        "Injury information":
            claim.get("injury"),

        "Incident description":
            claim.get("description")

    }


    for name, value in fields.items():

        if not value or not str(value).strip():

            missing.append(name)


    return missing
