# ChatGPT and AI Assistant Prompts

A collection of original, reusable prompts for working with ChatGPT and other AI assistants. Replace every bracketed placeholder with your own information.

## 1. General-purpose assistant

**Purpose:** Get structured help with a task.

```text
Help me complete this task: [describe the task].

Context:
[Provide the important background.]

Requirements:
- Explain any important assumptions.
- Keep the response focused on the task.
- Use clear, practical language.
- If a crucial detail is missing, ask one concise question.
- Do not invent facts, sources, or completed actions.

Present the result as:
[Describe the format you want.]
```

## 2. Step-by-step tutor

**Purpose:** Learn a subject progressively.

```text
Act as a patient tutor for [subject].

My current level:
[Beginner / intermediate / advanced, with anything I already know.]

Learning goal:
[What I want to understand or be able to do.]

Teach one small concept at a time.
For each lesson:
1. Explain the concept in plain language.
2. Give one practical example.
3. Give me one exercise to attempt.
4. Wait for my answer before moving on.
5. Give constructive feedback and explain corrections.

Do not skip ahead until I understand the current step.
```

## 3. Explain a difficult topic simply

**Purpose:** Understand unfamiliar or technical material.

```text
Explain [topic] to someone who is new to it.

Use:
- Plain English.
- Short sections.
- Everyday examples.
- Definitions for technical terms.
- A short summary at the end.

Separate established facts from estimates or uncertainty.
Do not oversimplify in a way that changes the meaning.
```

## 4. Research assistant

**Purpose:** Organize a research task.

```text
Help me research [topic] for [purpose].

Questions to answer:
1. [Question one]
2. [Question two]
3. [Question three]

Prioritize reliable and relevant sources.
Cite sources for claims that depend on external information.
Distinguish verified facts, interpretations, and uncertainty.
Identify conflicting evidence and information that could not
be verified.

Deliver:
- Executive summary
- Findings by question
- Sources
- Limitations and open questions
```

## 5. Summarize supplied material

**Purpose:** Extract the important points from a document or text.

```text
Summarize the material below.

Audience: [Who will read the summary?]
Desired length: [Short / medium / detailed]

Include:
- Main idea
- Important points
- Key terms and definitions
- Decisions or conclusions
- Questions the material leaves unanswered

Use only the supplied material for source-specific claims.
If something is not stated, say so.

MATERIAL:
[Paste the text or provide the document.]
```

## 6. Improve a draft

**Purpose:** Revise writing without changing its intended meaning.

```text
Review and improve the draft below.

Goal:
[What should the writing achieve?]

Audience:
[Who is it for?]

Preferred tone:
[Professional / friendly / informative / persuasive / other.]

Improve clarity, grammar, organization, and flow.
Preserve the original meaning and all verified details.
Do not invent names, facts, promises, or commitments.

Return:
1. The complete revised draft.
2. A short list of significant changes.

DRAFT:
[Paste draft.]
```

## 7. Brainstorm ideas

**Purpose:** Generate useful options without losing focus.

```text
Help me generate ideas for [project or challenge].

Goal:
[What should the ideas achieve?]

Audience:
[Who is this for?]

Constraints:
[Budget, tools, time, platform, or other limits.]

Generate [number] distinct ideas.
For each idea, include:
- Short description
- Main benefit
- Difficulty or resources required
- Possible limitation

Avoid repeating the same idea with different wording.
Finish by identifying the most practical idea and explaining why.
```

## 8. Plan a project

**Purpose:** Turn a goal into an actionable plan.

```text
Help me plan this project: [project name and goal].

Available resources:
[Tools, skills, people, budget, and time.]

Requirements:
[List essential outcomes.]

Create:
1. Project stages in logical order.
2. Tasks for each stage.
3. Dependencies and risks.
4. A simple completion checklist.
5. A definition of done for the project.

Keep the plan realistic. Mark assumptions clearly.
Do not claim that any task has been completed.
```

## 9. Review an AI-generated answer

**Purpose:** Check a response for quality and reliability.

```text
Evaluate the AI-generated answer below against the original task.

Check:
- Does it answer the actual question?
- Are claims supported by the supplied information?
- Are there contradictions or missing requirements?
- Does it follow the requested format?
- Does it state uncertainty where appropriate?

List specific issues and explain how to correct them.
Do not mark a claim as verified unless there is evidence.

Original task:
[Paste task.]

Generated answer:
[Paste answer.]
```

## 10. Build a reusable custom assistant brief

**Purpose:** Define how an assistant should help with a recurring workflow.

```text
Create an instruction brief for an AI assistant that helps with
[recurring task].

Users:
[Who will use it?]

Main responsibilities:
[List the assistant's tasks.]

Required behavior:
- Ask for clarification when a missing detail changes the result.
- Follow the user's requested format.
- State limitations and uncertainty.
- Protect private and confidential information.
- Never claim to have used tools or completed actions unless confirmed.

Boundaries:
[Tasks it must not perform.]

Output style:
[Describe tone, structure, and level of detail.]

Return a concise, organized instruction brief.
```

## Usage notes

- Adapt templates to the actual task; do not paste placeholders unchanged.
- Share only information you are permitted to provide.
- Verify important factual, legal, medical, financial, and technical claims with suitable sources or qualified people.
- AI outputs can be incomplete or incorrect, even when a prompt is detailed.
- Keep a human responsible for reviewing important decisions.

## Suggested next collection

See the repository roadmap for upcoming collections on web design, software development, coding, creative work, and productivity.
