# 03 — Practical Prompt Techniques

## 1. Zero-shot prompting

Ask directly without examples.

**Example:**  
"Summarize this paragraph in three bullet points for a beginner: [text]."

Use it when the task is straightforward and the expected result is easy to describe.

## 2. Few-shot prompting

Provide one or more examples of the pattern you want.

**Example:**

```text
Convert each item into a short label.

Input: "The application loads slowly."
Output: "Performance"

Input: "The page is difficult to read on a phone."
Output: "Mobile usability"

Now classify: "The contact form does not submit."
```

Examples should be accurate, relevant, and consistent.

## 3. Task decomposition

Break a large task into smaller stages.

**Example workflow:**
1. Identify the goal.
2. List requirements.
3. Draft a plan.
4. Complete one section.
5. Review against the requirements.

Use decomposition when a task has several dependent parts.

## 4. Output constraints

Specify the structure, length, tone, or data format.

**Example:**  
"Return a table with columns: term, plain-English meaning, and example. Include five rows."

Only request a format that suits the task.

## 5. Grounding in supplied sources

Tell the model which material to use and how to handle gaps.

**Example:**  
"Answer using only the text below. If the text does not contain the answer, say that the information is not provided. Distinguish direct statements from your own interpretation."

## 6. Clarification-first prompting

For ambiguous tasks, ask the model to identify the most important missing detail before proceeding.

**Example:**  
"If a missing detail would materially change the result, ask one concise clarification question. Otherwise, state a reasonable assumption and continue."

## 7. Critique and revision

Ask for a review against explicit criteria, then revise.

**Example:**  
"Review this draft for clarity, completeness, and consistency. List specific issues, then provide a revised version that preserves the original meaning."

## 8. Tool-use instructions

When an AI system has tools, describe when a tool is appropriate and what should be done with its result. Never assume a tool was used unless the system confirms it.

## 9. Safety and reliability

For important tasks:
- Request uncertainty to be stated.
- Ask for sources when factual research is required.
- Verify citations and calculations independently.
- Do not expose private data.
- Do not treat generated output as professional approval.

## Choosing a technique

| Situation | Useful technique |
|---|---|
| Simple, clear request | Zero-shot |
| Need a consistent pattern | Few-shot |
| Large multi-part project | Task decomposition |
| Strict structure required | Output constraints |
| Must rely on supplied material | Source grounding |
| Important detail is missing | Clarification-first |
| Draft needs improvement | Critique and revision |
