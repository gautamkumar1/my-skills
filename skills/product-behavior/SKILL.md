---
name: product-behavior
description: Turn a product goal, UX issue, or build prompt into concrete behavior and acceptance checks. Use when asked to apply product-behavior or improve how an app, website, game, or online tool responds, feels, handles failures, or stays reliable. Use only patterns that solve a problem in the prompt.
---

# Product behavior

Pick what the product should do first. Use a technical term only if it improves the instruction. This skill is not a checklist or a reason to expand scope.

## Workflow

1. Read the request and any existing product context. Identify the user, their action, and what should get easier or safer. Keep the user's constraints, including anything they want kept out of scope.
2. Choose zero to three relevant behaviors by default. For a broader review, use more only if each solves a distinct problem. Consult [the pattern guide](references/patterns.md) for concrete examples. Patterns outside the guide are welcome when they fit better. If none fit, answer the request directly without forcing a pattern.
3. For each behavior, write:
   - **When:** the user's action or the situation.
   - **What should happen:** one clear, observable rule in plain English.
   - **Check:** one pass/fail test. Add a meaningful failure or edge case when it could change the result.
   - **Optional term:** the label, only if it helps the reader or developer. Define it in a few common words. If passive voice is requested, phrase requirements and checks accordingly: “The receipt should be shown only after payment is confirmed.”
4. Match the request:
   - **Ideas or review:** recommend the smallest useful change first and explain the tradeoff. Do not change files just because an idea was mentioned.
   - **Write or improve a build prompt:** return an agent-ready behavior section with checks. Keep existing scope and constraints.
   - **Build or fix:** if the project is available and editing is authorized, inspect the current behavior, implement the smallest fitting change, and verify it through the entry point in use. If access is missing, give a build-ready spec and say what was not implemented or tested.
5. Before finishing, remove any suggestion that has no clear user benefit, duplicates an existing behavior, makes a stronger guarantee than is needed, or cannot be checked as written. If a number such as a timeout is proposed, label it as a starting value unless it was supplied or measured.

## Guardrails

- For payments, signing, publishing, permissions, and other consequential actions, show a pending state until success has been confirmed. Do not claim success from a fast-looking interface.
- Do not silently change the scope from UX into infrastructure, redesign the product, or add optional features. Follow the project's accessibility and reduced-motion requirements.
- For reliability claims, name the operation, failure conditions, and promise. A passing test is not a proof that all concurrent executions are correct.
- Never say a behavior was implemented or validated unless the relevant action was actually taken. Clear instructions and example checks are not executed tests.
