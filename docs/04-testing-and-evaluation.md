# 04 — Testing and Evaluating Prompts

A prompt is not reliable just because it sounds detailed. Test it against realistic examples and inspect the results.

## 1. Define success first

Before testing, write down what a good answer must achieve.

Possible criteria:
- Relevance to the task.
- Factual accuracy.
- Completeness.
- Clear organization.
- Correct format.
- Compliance with constraints.
- Appropriate handling of uncertainty.

## 2. Build a small test set

Prepare several different inputs:
- A normal, expected input.
- An incomplete input.
- An unusual but valid input.
- An input containing irrelevant information.
- An input that tests a stated boundary.

Do not use private or confidential data as test material.

## 3. Score the output

Use a simple 1–5 scale for each criterion.

| Score | Meaning |
|---|---|
| 1 | Unacceptable |
| 2 | Major problems |
| 3 | Usable but needs revision |
| 4 | Good |
| 5 | Meets the requirement very well |

Record the reason for each score. A score without evidence is not very useful.

## 4. Improve one thing at a time

When a prompt fails:
1. Identify the exact failure.
2. Find the instruction or missing context related to it.
3. Change one relevant part.
4. Run the same test again.
5. Compare the outputs.

Changing many things at once makes it harder to identify what helped.

## 5. Prompt test record

Copy this template:

```text
PROMPT NAME:
VERSION:
DATE:

GOAL:
TEST INPUT:
EXPECTED RESULT:
ACTUAL RESULT:

RELEVANCE (1-5):
ACCURACY (1-5):
COMPLETENESS (1-5):
FORMAT (1-5):
CONSTRAINTS (1-5):

WHAT FAILED:
CHANGE MADE:
NEXT TEST:
```

## 6. Final review checklist

- [ ] Does the prompt state a clear objective?
- [ ] Is the necessary context supplied?
- [ ] Are the constraints understandable?
- [ ] Is the requested output format practical?
- [ ] Does it handle missing information appropriately?
- [ ] Has it been tested with more than one input?
- [ ] Have important claims been verified?
- [ ] Does it avoid requesting unnecessary personal information?

## 7. Remember

Prompt testing improves consistency, but it cannot guarantee that an AI system will always be correct. Keep human review in the workflow.
