# 02 — The OLAFBOD Prompt Framework

Use this framework to plan prompts for tasks that need more than a one-line request.

## The framework

| Part | Purpose | Question |
|---|---|---|
| Objective | Defines the task | What must be done? |
| Lens | Sets role or perspective | What useful expertise or viewpoint is needed? |
| Audience | Identifies who the result is for | Who will use or read it? |
| Facts and context | Supplies relevant information | What does the AI need to know? |
| Boundaries | Sets limits and requirements | What should it include, avoid, or preserve? |
| Output | Defines the deliverable | What format and level of detail are expected? |
| Demonstration | Gives examples when useful | What does a good result look like? |

The framework is a planning aid, not a mandatory formula. Leave out sections that do not help.

## Copy-and-use template

```text
OBJECTIVE:
[Describe the exact task.]

LENS:
[Specify a useful role or perspective, if needed.]

AUDIENCE:
[Describe the intended reader or user.]

FACTS AND CONTEXT:
[Provide relevant background and source material.]

BOUNDARIES:
[State requirements, exclusions, length, tone, and other limits.]

OUTPUT:
[Describe the required format and structure.]

DEMONSTRATION:
[Add a short example if it will clarify the expected result.]
```

## Example: learning a technical topic

```text
OBJECTIVE:
Teach me the basics of Python functions.

LENS:
Act as a patient programming tutor.

AUDIENCE:
A beginner with basic knowledge of variables.

FACTS AND CONTEXT:
I am learning on a mobile device.

BOUNDARIES:
Use plain language. Introduce one idea at a time.
Do not assume I know advanced programming terms.

OUTPUT:
Explain the concept, show one short example, then give
one exercise and wait for my attempt.

DEMONSTRATION:
Use a small function that greets a person by name.
```

## Practical advice

- Give the AI the real task, not a vague topic.
- Include source material when the answer must be grounded in it.
- Separate instructions from quoted or supplied data.
- State what the model should do when information is missing.
- Ask for a useful result, not hidden internal reasoning.
- Review the response and refine the prompt when necessary.
