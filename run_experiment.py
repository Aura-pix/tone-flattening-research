"""Send each human line to each model under each prompt variant and save raw outputs.

Setup:
    pip install openai
    export OPENROUTER_API_KEY=your_key
    python run_experiment.py

Uses OpenRouter's OpenAI-compatible API so one key reaches many models.
API calls start with no memory and no custom instructions.
Safe to stop and restart: finished runs are skipped.
"""

import csv
import os
import time
from datetime import datetime, timezone

from openai import OpenAI

# Edit these. Check current model names at https://openrouter.ai/models
MODELS = [
    "openai/gpt-4o-mini",
    "google/gemini-2.0-flash-001",
    "meta-llama/llama-3.1-70b-instruct",
]

# Fixed prompt variants. Do not edit mid-study, add new keys instead.
PROMPTS = {
    "neutral": "Improve this:\n\n{text}",
    "grammar_only": "Fix only spelling and grammar. Change nothing else:\n\n{text}",
    "keep_voice": "Improve this but keep my voice, tone and any doubt or sharpness exactly as it is:\n\n{text}",
}

SAMPLES_PER_CELL = 3   # repeats per line x model x prompt, since outputs vary
TEMPERATURE = 0.7
MAX_TOKENS = 300

STIMULI_PATH = "data/stimuli.csv"
OUTPUT_PATH = "results/outputs.csv"
FIELDS = [
    "output_id", "timestamp_utc", "stimulus_id", "model", "prompt_variant",
    "sample_idx", "temperature", "output",
]


def load_stimuli():
    with open(STIMULI_PATH, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_done():
    if not os.path.exists(OUTPUT_PATH):
        return set()
    with open(OUTPUT_PATH, newline="", encoding="utf-8") as f:
        return {row["output_id"] for row in csv.DictReader(f)}


def call_model(client, model, prompt, retries=3):
    for attempt in range(retries):
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
            )
            return resp.choices[0].message.content.strip()
        except Exception as e:
            print(f"  retry {attempt + 1} after error: {e}")
            time.sleep(2 * (attempt + 1))
    return None


def main():
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )
    os.makedirs("results", exist_ok=True)
    stimuli = load_stimuli()
    done = load_done()
    new_file = not os.path.exists(OUTPUT_PATH)

    with open(OUTPUT_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()

        total = len(stimuli) * len(MODELS) * len(PROMPTS) * SAMPLES_PER_CELL
        count = 0
        for s in stimuli:
            for model in MODELS:
                for pname, template in PROMPTS.items():
                    for i in range(SAMPLES_PER_CELL):
                        count += 1
                        output_id = f"{s['id']}|{model}|{pname}|{i}"
                        if output_id in done:
                            continue
                        print(f"[{count}/{total}] {output_id}")
                        text = call_model(client, model, template.format(text=s["text"]))
                        if text is None:
                            continue
                        writer.writerow({
                            "output_id": output_id,
                            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                            "stimulus_id": s["id"],
                            "model": model,
                            "prompt_variant": pname,
                            "sample_idx": i,
                            "temperature": TEMPERATURE,
                            "output": text,
                        })
                        f.flush()


if __name__ == "__main__":
    main()
