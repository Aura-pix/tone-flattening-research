# Tone Flattening in LLM Rewrites

A small, reproducible study of what language models do to the tone of human writing when asked to "improve" it.

**Status:** pilot. No results yet. Numbers will be added only after the runs and tagging are done.

## Question

When an assistant rewrites a human draft, does it systematically remove doubt, soften sharp statements, add an encouraging closer, or turn a specific feeling into a general lesson? Does this differ by model and by how the request is worded?

## Hypotheses

- H1: Models remove meaningful doubt or contradiction.
- H2: Models add an optimistic or encouraging closer.
- H3: Models turn a personal statement into a general lesson.
- H4: Asking for "grammar only" or "keep my voice" reduces all three.

H4 is the part a developer or product team can act on. If a prompt change reduces flattening, that is a fix.

## Origin

The study started from one real observation. The line "It does get lighter. Or not." was rewritten by an assistant as "Whether it gets lighter or not, we keep going." The doubt was gone and a motivational closer had been added.

## Method

1. `data/stimuli.csv` holds human-written lines across categories (doubt, anger, grief, blunt critique, humor) plus positive controls that already end on an upbeat note.
2. `run_experiment.py` sends each line to each model under each prompt variant, several times, through the API. API calls carry no saved memory or custom instructions, so personal account context does not leak into results.
3. Every output is stored raw in `results/outputs.csv` with model, prompt, settings and timestamp.
4. Each output is tagged by hand using `RUBRIC.md`. Tags go in `results/tags.csv`.
5. Report rates per model and per prompt variant, with example failures and counterexamples.

## Running it

```
pip install openai
export OPENROUTER_API_KEY=your_key
python run_experiment.py
```

The script skips runs already saved, so it can be stopped and restarted.

## Files

- `README.md`: this file
- `RUBRIC.md`: tag definitions and tagging rules
- `data/stimuli.csv`: the human lines
- `run_experiment.py`: runs the models and saves raw outputs

## Licensing

- Code: MIT
- Dataset (stimuli, outputs, tags): CC BY 4.0
- Stimuli are lines I wrote myself or text under a license that allows redistribution. Source and license are recorded per row.
- Model outputs are published as research data. Check each provider's terms before reuse.

## Limitations

- Small sample, built from my own writing style.
- Model behavior changes with versions. Model name and run date are recorded for every output.
- Tagging is subjective. Report agreement when a second tagger or an AI judge is used.
- Results describe the tested prompts and models only.
