# OLAFBOD AI Development Toolkit (OADT)

A lightweight, local-first developer toolkit that turns OLAFBOD's prompt-engineering practices into practical tools.

## Version 1.0 scope

The first release is an offline Python command-line Prompt Studio. It can:

- List prompts in the local library.
- Display a prompt by its ID.
- Search prompt titles, categories, descriptions, and templates.
- Add original prompts to a local JSON library.
- Run on Android through Termux or on a desktop with Python 3.10+.

No API key or internet connection is required. The toolkit does not send prompt content anywhere.

## Quick start

From the repository root:

```bash
cd toolkit
python oadt.py list
python oadt.py show general-task
python oadt.py search coding
```

Add a prompt:

```bash
python oadt.py add --title "Explain Python code" --category learning --description "Explains a short code sample" --template "Explain this Python code in simple steps:\n\n{code}"
```

Then list the library to see the generated prompt ID.

## Data and privacy

- Prompt data is stored in `toolkit/data/prompts.json`.
- The data file is created automatically if missing.
- Do not store passwords, API keys, private records, or confidential material in prompts.
- Back up the JSON file before manually editing it.

## Development and tests

Run the test suite from the repository root:

```bash
python -m unittest discover -s toolkit/tests -v
```

## Roadmap

1. **Prompt Studio CLI** — local prompt library and search (current).
2. Prompt variables and safe template rendering.
3. Prompt evaluation records and scoring.
4. Code Assistant utilities for local code explanation and review checklists.
5. Optional AI-provider adapters, disabled unless a user explicitly configures them.
6. Lightweight mobile-friendly web interface.

## Design principles

- Small modules with clear responsibilities.
- Local-first defaults and no hidden network calls.
- Standard-library-first Python for easy Termux installation.
- Tests for core behavior.
- Human review for generated or AI-assisted output.

This is an original OLAFBOD project. Third-party repositories are references for learning; their code, data, and licenses must be reviewed before any reuse.
