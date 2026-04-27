---
name: brainstorming
description: Use before creative or behavior-changing work to turn a rough idea into an approved design through context gathering, questions, alternatives, and structured validation
---

# Brainstorming Ideas Into Designs

Help turn a rough idea into a design that is clear enough to implement safely.

Start by understanding the current project context, then refine the idea through focused questions, alternatives, and incremental validation.

**Announce at start:** "I'm using the brainstorming skill to turn this idea into an approved design before implementation."

<HARD-GATE>
Do not write implementation code, scaffold a project, or start execution work until you have presented a design and the user has approved it. This applies even when the work seems simple. The design can be short, but it still needs to exist.
</HARD-GATE>

## Checklist

Work through these in order:

1. **Explore project context**
   - Read relevant files, docs, and recent changes first
2. **Offer visual companion** (if upcoming questions are genuinely visual)
   - Ask once for consent before using the visual branch
   - Keep this as its own message, not combined with clarifying questions
   - Skip this step when the design work is primarily textual
3. **Ask clarifying questions**
   - One question at a time
   - Focus on goals, constraints, and success criteria
4. **Propose 2-3 approaches**
   - Include tradeoffs and a recommendation
5. **Present the design**
   - Break it into sections sized to the complexity
   - Confirm each section before moving on
6. **Propose writing the design down**
   - Suggest a default path such as `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`
   - Let the user confirm that path, override it, or decline a written artifact
7. **Review the written design** (if one is created)
   - Use `spec-document-reviewer-prompt.md` as a self-review or human review checklist
8. **User reviews written design** (if one is created)
   - Make requested changes before moving on
9. **Choose the next step**
   - Continue refining
   - Turn the design into a plan
   - Start implementation only after approval

## Process Flow

```dot
digraph brainstorming {
    "Explore project context" [shape=box];
    "Visual questions ahead?" [shape=diamond];
    "Offer Visual Companion\n(own message, no other content)" [shape=box];
    "Ask clarifying questions" [shape=box];
    "Propose 2-3 approaches" [shape=box];
    "Present design sections" [shape=box];
    "User approves design?" [shape=diamond];
    "Propose writing design note/spec?" [shape=diamond];
    "Write design doc" [shape=box];
    "Review written design" [shape=box];
    "User reviews written design?" [shape=diamond];
    "Choose next step" [shape=doublecircle];

    "Explore project context" -> "Visual questions ahead?";
    "Visual questions ahead?" -> "Offer Visual Companion\n(own message, no other content)" [label="yes"];
    "Visual questions ahead?" -> "Ask clarifying questions" [label="no"];
    "Offer Visual Companion\n(own message, no other content)" -> "Ask clarifying questions";
    "Ask clarifying questions" -> "Propose 2-3 approaches";
    "Propose 2-3 approaches" -> "Present design sections";
    "Present design sections" -> "User approves design?";
    "User approves design?" -> "Present design sections" [label="no, revise"];
    "User approves design?" -> "Propose writing design note/spec?" [label="yes"];
    "Propose writing design note/spec?" -> "Write design doc" [label="yes"];
    "Propose writing design note/spec?" -> "Choose next step" [label="no"];
    "Write design doc" -> "Review written design";
    "Review written design" -> "User reviews written design?";
    "User reviews written design?" -> "Write design doc" [label="changes requested"];
    "User reviews written design?" -> "Choose next step" [label="approved"];
}
```

The terminal state is choosing the next step deliberately. Do not assume the workflow must jump into a specific implementation skill. Planning, further refinement, and implementation are separate decisions after the design is approved.

## The Process

### Understanding the idea

- Check out the current project state first: files, docs, recent changes, and surrounding patterns
- Before asking detailed questions, assess scope. If the request actually describes multiple independent subsystems, flag that immediately instead of refining details too early
- If the project is too large for one design, help decompose it into smaller sub-projects: what the independent pieces are, how they relate, and what order they should be tackled
- For appropriately scoped work, ask questions one at a time to refine the idea
- Prefer multiple choice when it reduces ambiguity cleanly, but open-ended questions are fine when exploration is needed
- Only one question per message. If a topic needs more exploration, break it into multiple turns
- Focus on understanding purpose, constraints, dependencies, and success criteria

### Exploring approaches

- Propose 2-3 real approaches with tradeoffs
- Present options conversationally with your recommendation and reasoning
- Lead with your recommended option and explain why it is the best fit for the stated goals and constraints
- Avoid fake alternatives. The options should differ in structure, complexity, risk, or operating model in ways that matter

### Presenting the design

- Once you understand what you are building, present the design
- Scale each section to its complexity: a few sentences if straightforward, more detail if the choice is nuanced or easy to misread
- Ask after each section whether it looks right so far
- Cover the pieces needed to implement safely: architecture, major components, boundaries, data flow, error handling, and testing strategy
- Be ready to go back and clarify if something does not make sense

### Design for isolation and clarity

- Break the system into smaller units that each have one clear purpose, communicate through well-defined interfaces, and can be understood and tested independently
- For each unit, be able to answer: what does it do, how do you use it, and what does it depend on?
- If someone cannot understand what a unit does without reading its internals, or if changing internals would likely break consumers, the boundaries need work
- Smaller, well-bounded units are easier to reason about and easier to change safely. When a file or component keeps growing, that is often a sign it is doing too much

### Working in existing codebases

- Explore the current structure before proposing changes. Follow existing patterns where they are serving the codebase well
- Where existing code has problems that directly affect the work, include targeted improvements as part of the design
- Do not propose unrelated refactoring. Stay focused on what supports the current goal

## After the Design

### Documentation

Always propose writing the validated design down before moving on. Suggest a default path such as:

`docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`

User preferences override that default. Ask whether they want it written there, written somewhere else, or kept as an approved conversational design only.

If they want a written artifact:
- write the design note or spec
- add `Document type: source_design` near the top of the written document
- keep it concrete enough to guide planning or implementation
- do not assume the design doc will be kept permanently; finishing decides whether to keep it, extract from it, or delete it
- prefer a durable artifact when the work is large enough that memory alone is risky

### Design Review

After writing the design document, review it with fresh eyes using `spec-document-reviewer-prompt.md` as a checklist.

Look for:

1. **Placeholder scan:** Any `TBD`, `TODO`, incomplete sections, or vague requirements? Fix them.
2. **Internal consistency:** Do any sections contradict each other? Does the architecture match the described behavior?
3. **Scope check:** Is this focused enough for one implementation effort, or does it still need decomposition?
4. **Ambiguity check:** Could a requirement be interpreted two different ways? If so, make one interpretation explicit.

Fix issues inline before asking the user to review.

### User Review Gate

If a written design exists, ask the user to review it before planning or implementation. If they request changes, make them and re-run the design review pass. Only move on once the design itself is approved.

### Next Step

After the design is approved, choose deliberately:

- continue refining if important uncertainty remains
- turn the design into an implementation plan
- begin execution only when the design is clear enough and the user wants to proceed

## Design Principles

- **One question at a time** - avoid overwhelming the user
- **Multiple choice preferred when useful** - easier to answer than open-ended when it reduces ambiguity
- **YAGNI ruthlessly** - remove unnecessary features from the design
- **Explore alternatives** - compare real options before settling
- **Incremental validation** - confirm the design in sections
- **Clear boundaries** - prefer smaller units with explicit responsibilities
- **Be flexible** - go back and clarify when something does not make sense

## Visual Companion

A browser-based companion for showing mockups, diagrams, and visual options during brainstorming. Accepting the companion means it is available for questions that benefit from visual treatment; it does not mean every question should go through the browser.

**Offering the companion:** When you anticipate that upcoming questions will involve visual content such as mockups, layouts, or diagrams, offer it once for consent:

> "Some of what we're working on might be easier to explain if I can show it to you in a web browser. I can put together mockups, diagrams, comparisons, and other visuals as we go. Want to try it?"

Keep this offer as its own message. Do not combine it with clarifying questions, context summaries, or any other content. If the user declines, continue with text-only brainstorming.

**Per-question decision:** Even after the user accepts, decide for each question whether to use the browser or the terminal. The test is: would the user understand this better by seeing it than by reading it?

- **Use the browser** for content that is visual: mockups, wireframes, layout comparisons, architecture diagrams, side-by-side visual designs
- **Use the terminal** for content that is primarily textual: requirements questions, conceptual choices, tradeoff lists, scope decisions, API or data model choices

A question about a UI topic is not automatically a visual question. Conceptual discussion stays in the terminal; visual comparison goes in the browser.

If a visual branch would help, follow `visual-companion.md` and use the scripts in `scripts/`.
