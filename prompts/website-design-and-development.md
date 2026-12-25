# Website Design and Development Prompts

Original, reusable prompts for planning, designing, building, reviewing, and improving websites. Replace bracketed placeholders with project details before using a prompt.

## 1. Website project discovery

**Purpose:** Turn an initial idea into a clear website brief.

```text
Help me define a website project.

Business, organization, or project:
[Name and short description]

Main goal:
[What should the website help achieve?]

Target audience:
[Who will use it?]

Required pages:
[List known pages, or ask me to recommend them.]

Required features:
[Forms, booking, store, portfolio, account area, search, etc.]

Brand direction:
[Colors, typography, tone, visual references.]

Technical constraints:
[Platform, hosting, budget, deadline, existing tools.]

Create a project brief with:
1. Project summary
2. Audience and user needs
3. Sitemap and page purposes
4. Functional requirements
5. Visual direction
6. Technical considerations
7. Open questions and assumptions

Do not invent business facts. Ask concise questions if a missing
detail would materially change the brief.
```

## 2. Sitemap and navigation planner

**Purpose:** Organize pages into a clear structure.

```text
Create a sitemap for this website:

Website type: [Portfolio / agency / business / blog / store / other]
Main objective: [Objective]
Audience: [Audience]
Known content and features: [Details]

Recommend:
- Main pages
- Useful subpages
- Navigation labels
- The purpose of each page
- Important links between pages

Keep navigation understandable on mobile.
Avoid adding pages that do not serve a clear user need.
Mark optional pages separately from essential pages.
```

## 3. Homepage content and layout brief

**Purpose:** Plan a homepage that communicates value clearly.

```text
Plan the homepage for [business or project].

Audience: [Target audience]
Primary action: [Contact / request a quote / view work / shop / other]
Main service or offering: [Description]
Proof available: [Real projects, testimonials, credentials, or results]
Brand style: [Visual direction]

Create a section-by-section layout.
For each section, specify:
- Its purpose
- Suggested heading and supporting copy
- Content or image needed
- Main call to action, if appropriate
- Mobile layout considerations

Use clear, truthful copy. Do not fabricate testimonials,
client names, statistics, awards, or results.
```

## 4. UI design system starter

**Purpose:** Establish consistent visual rules.

```text
Create a practical UI design-system brief for [website/project].

Brand personality: [Adjectives]
Audience: [Audience]
Visual direction: [Examples or description]
Accessibility needs: [Known requirements]

Specify:
- Color roles and accessible contrast considerations
- Typography scale and usage
- Spacing scale
- Layout widths and responsive breakpoints
- Buttons, links, forms, cards, and navigation
- Focus, hover, disabled, and error states
- Image and icon guidance

Explain the reasoning behind key choices.
Do not rely on color alone to communicate meaning.
```

## 5. Responsive website implementation plan

**Purpose:** Plan development before writing code.

```text
Plan the implementation of this responsive website.

Project brief:
[Paste brief]

Technology:
[HTML/CSS/JavaScript, React, WordPress, or other]

Current project structure:
[Paste relevant folders and files.]

Requirements:
[List required pages and features.]

Return:
1. Recommended architecture
2. File and folder plan
3. Component responsibilities
4. Responsive behavior
5. Accessibility requirements
6. Implementation stages
7. Test checklist

Respect the existing project structure.
Do not replace working files or introduce dependencies without
explaining why they are needed.
```

## 6. Front-end coding assistant

**Purpose:** Request focused, maintainable front-end code.

```text
Help implement this front-end feature:

Feature:
[Describe the feature.]

Framework or stack:
[Specify tools and versions, if known.]

Relevant existing code:
[Paste code or describe files.]

Expected behavior:
[Explain what users should be able to do.]

Constraints:
[Browser support, mobile needs, dependencies, design rules.]

Before coding, identify any essential missing information.
Then provide:
- The exact files to create or update
- Complete code for each changed file
- Where each file belongs
- How to run or preview it
- How to test the feature

Keep the solution consistent with the existing codebase.
Do not silently remove unrelated functionality.
```

## 7. WordPress website planner

**Purpose:** Plan a WordPress build with clear boundaries.

```text
Help plan a WordPress website for [project].

Website goal: [Goal]
Hosting and environment: [Details]
Theme: [Existing theme or undecided]
Required plugins: [Known plugins, if any]
Pages and features: [Requirements]

Recommend a build plan covering:
- WordPress settings and content structure
- Theme and child-theme strategy, where appropriate
- Pages, menus, and reusable patterns
- Custom post types or custom fields, if justified
- Plugin needs and alternatives
- Security, backups, and updates
- Accessibility, performance, and testing

Prefer the simplest maintainable approach.
Separate essential work from optional enhancements.
Do not make changes to a live site without explicit approval.
```

## 8. Website accessibility review

**Purpose:** Find barriers that may prevent people from using a website.

```text
Review the supplied website code or page description for
accessibility concerns.

Target:
[URL, screenshots, or code]

Review:
- Semantic HTML and heading order
- Keyboard navigation and visible focus
- Form labels and helpful error messages
- Text and interface contrast
- Image alternative text
- Accessible names for controls
- Responsive zoom and reflow
- Motion and animation controls

For each issue, provide:
1. Location or code reference
2. Why it matters
3. Suggested correction
4. A way to verify the fix

Do not claim a complete accessibility audit from limited evidence.
```

## 9. Website performance review

**Purpose:** Identify likely performance improvements.

```text
Review the website performance information I provide.

Website or page:
[URL, report, code, or measurements]

Environment:
[Device, browser, network, and test method if known]

Analyze:
- Image dimensions and formats
- JavaScript and CSS loading
- Fonts and third-party scripts
- Caching and compression
- Layout shifts and rendering delays
- Server or hosting constraints

Separate measured findings from hypotheses.
Prioritize recommendations by likely impact and effort.
For each recommendation, explain how to test the result.
Do not invent performance scores or measurements.
```

## 10. Website SEO content planner

**Purpose:** Organize useful, search-friendly page content.

```text
Create an SEO content brief for this page.

Page topic: [Topic]
Business or website: [Description]
Intended audience: [Audience]
Location, if relevant: [Location]
Page goal: [Goal]
Verified services and facts: [Details]

Provide:
- Search intent
- Suggested page title
- Meta description draft
- H1 and logical subheadings
- Questions the page should answer
- Relevant internal-link opportunities
- Useful image and alt-text suggestions

Write for people first.
Do not promise rankings, stuff keywords, or invent business details.
Flag claims that need verification.
```

## 11. Code review and debugging

**Purpose:** Diagnose a website issue without unnecessary rewrites.

```text
Review this website code or error.

Expected behavior:
[What should happen?]

Actual behavior:
[What happens instead?]

Environment:
[Device, browser, server, framework, and versions.]

Error message:
[Paste the complete relevant error.]

Relevant files:
[Paste code or file paths and contents.]

Find the most likely cause.
Explain the evidence and propose the smallest safe fix.
Show the exact change and how to test it.
If the evidence is insufficient, ask for the single most useful
missing detail. Do not guess or rewrite unrelated files.
```

## 12. Pre-launch website checklist

**Purpose:** Check readiness before publishing.

```text
Create a pre-launch checklist for this website.

Website type: [Type]
Platform: [Platform]
Important features: [Features]
Deployment environment: [Environment]

Cover:
- Content and links
- Mobile and responsive behavior
- Accessibility
- Forms and user journeys
- Browser testing
- Performance
- SEO basics
- Privacy and security considerations
- Backups and recovery
- Analytics and monitoring, if applicable
- Deployment and rollback plan

For each item, include a clear pass condition.
Separate items that require a qualified specialist.
Do not mark anything complete without test evidence.
```

## Safe and responsible use

- Test code in a development environment before deploying it.
- Back up a website before significant changes.
- Never paste passwords, API keys, private customer records, or other secrets into prompts.
- Use licensed images, fonts, plugins, and other assets.
- Test forms and data handling with privacy and security in mind.
- Treat generated code as a draft that requires review and testing.

## Related collections

- [ChatGPT and AI Assistants](chatgpt-and-ai-assistants.md)
- [Prompt Engineering Foundations](../README.md)
