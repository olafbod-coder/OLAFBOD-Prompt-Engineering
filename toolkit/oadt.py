#!/usr/bin/env python3
"""OLAFBOD AI Development Toolkit: local-first prompt library CLI."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
DEFAULT_DATA_FILE = ROOT / "data" / "prompts.json"


class PromptStore:
    """Read and write prompt records in a local JSON file."""

    def __init__(self, data_file: Path = DEFAULT_DATA_FILE) -> None:
        self.data_file = Path(data_file)

    def load(self) -> list[dict[str, str]]:
        if not self.data_file.exists():
            return []
        try:
            data: Any = json.loads(self.data_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Prompt library contains invalid JSON: {exc}") from exc
        if not isinstance(data, list):
            raise ValueError("Prompt library must contain a JSON list.")
        for index, item in enumerate(data):
            if not isinstance(item, dict):
                raise ValueError(f"Prompt record {index + 1} must be an object.")
            required = ("id", "title", "category", "description", "template")
            if any(not isinstance(item.get(key), str) for key in required):
                raise ValueError(f"Prompt record {index + 1} has missing or invalid fields.")
        return data

    def save(self, prompts: list[dict[str, str]]) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.data_file.write_text(
            json.dumps(prompts, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    def add(
        self, title: str, category: str, description: str, template: str
    ) -> dict[str, str]:
        values = {
            "title": title.strip(),
            "category": category.strip().lower(),
            "description": description.strip(),
            "template": template.strip(),
        }
        if not all(values.values()):
            raise ValueError("Title, category, description, and template are required.")

        prompts = self.load()
        base_id = re.sub(r"[^a-z0-9]+", "-", values["title"].lower()).strip("-")
        if not base_id:
            base_id = "prompt"
        existing = {item["id"] for item in prompts}
        prompt_id = base_id
        suffix = 2
        while prompt_id in existing:
            prompt_id = f"{base_id}-{suffix}"
            suffix += 1

        prompt = {"id": prompt_id, **values}
        prompts.append(prompt)
        self.save(prompts)
        return prompt

    def find(self, prompt_id: str) -> dict[str, str] | None:
        return next((p for p in self.load() if p["id"] == prompt_id), None)

    def search(self, term: str) -> list[dict[str, str]]:
        needle = term.casefold()
        return [
            prompt
            for prompt in self.load()
            if needle
            in " ".join(prompt.values()).casefold()
        ]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="oadt",
        description="OLAFBOD AI Development Toolkit — local Prompt Studio",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="List all saved prompts")

    show_parser = subparsers.add_parser("show", help="Show one prompt")
    show_parser.add_argument("prompt_id")

    search_parser = subparsers.add_parser("search", help="Search the prompt library")
    search_parser.add_argument("term")

    add_parser = subparsers.add_parser("add", help="Add a prompt to the local library")
    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--template", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    store = PromptStore()
    try:
        if args.command == "list":
            prompts = store.load()
            if not prompts:
                print("No prompts saved yet.")
            for prompt in prompts:
                print(f'{prompt["id"]}  [{prompt["category"]}]  {prompt["title"]}')
        elif args.command == "show":
            prompt = store.find(args.prompt_id)
            if prompt is None:
                print(f"Prompt not found: {args.prompt_id}", file=sys.stderr)
                return 1
            print(f'{prompt["title"]} ({prompt["id"]})')
            print(f'Category: {prompt["category"]}')
            print(prompt["description"])
            print("\n" + prompt["template"])
        elif args.command == "search":
            matches = store.search(args.term)
            if not matches:
                print("No matching prompts found.")
            for prompt in matches:
                print(f'{prompt["id"]}  [{prompt["category"]}]  {prompt["title"]}')
        elif args.command == "add":
            prompt = store.add(
                args.title, args.category, args.description, args.template
            )
            print(f'Saved prompt: {prompt["id"]}')
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
