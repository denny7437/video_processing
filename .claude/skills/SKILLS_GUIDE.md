# User-Level Skills — Usage Guide

Eight skills installed at `~/.claude/skills/`, available in every project.
Sources: [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills),
[testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill),
[AlmogBaku/debug-skill](https://github.com/AlmogBaku/debug-skill).

Claude Code auto-loads skills based on the user's request — you usually don't
type the skill name. The trigger phrases below are what tip Claude into
loading each one.

| # | Skill | Folder | Domain | What it does |
|---|---|---|---|---|
| 1 | [debugging-code](./debugging-code/SKILL.md) | `debugging-code/` | Quality | Interactive debugger — breakpoints, step, inspect live state |
| 2 | [secure-code-guardian](./secure-code-guardian/SKILL.md) | `secure-code-guardian/` | Security | Auth, input validation, OWASP Top 10, hashing, JWT, CSP |
| 3 | [feature-forge](./feature-forge/SKILL.md) | `feature-forge/` | Workflow | Turns an idea into a structured plan: goals, reqs, steps, priorities |
| 4 | [code-reviewer](./code-reviewer/SKILL.md) | `code-reviewer/` | Quality | Senior-engineer code review: bugs, security, N+1s, smells |
| 5 | [playwright-skill](./playwright-skill/SKILL.md) | `playwright-skill/` | Testing | Battle-tested Playwright patterns for E2E/API/visual tests |
| 6 | [rag-architect](./rag-architect/SKILL.md) | `rag-architect/` | Data/ML | Designs production RAG: chunking, embeddings, retrieval, eval |
| 7 | [the-fool](./the-fool/SKILL.md) | `the-fool/` | Workflow | Critique mode — devil's advocate, pre-mortem, red team |
| 8 | [spec-miner](./spec-miner/SKILL.md) | `spec-miner/` | Workflow | Reverse-engineers specs out of legacy/undocumented code |

Numbers match the original Instagram carousel (slides 1–8).

---

## 1. debugging-code

Interactive debugger — set breakpoints, step line-by-line, inspect live
variables, evaluate expressions against a running program, walk the call
stack. Backed by the `dap` CLI (DAP protocol daemon).

**Use when**
- Claude says "all done" but the browser shows a white screen
- A program crashes or throws an unexpected exception
- You need to know how execution reached a specific state
- Print-statement debugging stopped being enough

**Trigger phrases**
> "debug this", "step through", "set a breakpoint", "why is `x` undefined
> here", "the test fails — find the real cause", "white screen"

**Setup required** — installs the `dap` CLI (one-time):
```bash
brew install AlmogBaku/tap/dap        # macOS
# or follow the install instructions in the SKILL.md for Linux/Windows
```
The skill will ask before installing. Supports JS/TS, Python, Go, Rust, and
any language with a Debug Adapter Protocol implementation.

**Try it**
```
The /dashboard page is blank in dev. Debug it — set a breakpoint in
getUserTheme and tell me which variable is undefined and why.
```

---

## 2. secure-code-guardian

Implements security correctly the first time: password hashing, input
validation, JWT/session setup, CORS/CSP, OWASP Top 10 prevention. Not a
post-hoc auditor — it writes the secure code as you build the feature.

**Use when**
- Building auth, login, registration, or password reset
- Accepting user input that hits the DB or filesystem
- Wiring payments, refunds, applications, anything with money or PII
- Setting up JWT, session cookies, OAuth callbacks
- Configuring CORS, CSP, rate limiting, file uploads

**Trigger phrases**
> "add login", "hash passwords", "JWT auth", "sanitize this input",
> "is this SQL safe", "set up CORS", "OWASP", "secure file upload",
> "rate limit this endpoint"

**Output** — Working code that's already secure: parameterized queries,
bcrypt/argon2 hashing, Zod/Joi validation, proper headers — plus a brief
threat-model note explaining what each piece defends against.

**Try it**
```
Implement POST /login. Email + password, bcrypt, return a JWT, lock the
account after 5 failed attempts within 15 minutes. Express + Postgres.
```

---

## 3. feature-forge

Runs a structured requirements workshop and turns a vague idea into a
spec: goal, user stories, functional + non-functional requirements
(EARS format), acceptance criteria, build steps, constraints, priorities.

**Use when**
- An idea exists but there's no plan ("we should build X")
- The project sounds expensive and complex but has no structure
- You need a PRD, requirements doc, or implementation checklist
- Aligning a team on "what does done look like"

**Trigger phrases**
> "turn this idea into a plan", "feature spec", "user stories",
> "requirements for…", "PRD", "acceptance criteria", "what should we
> build first"

**Output** — One document with: Goal, Requirements, Build Steps (numbered,
prioritized), Constraints, Next Steps checklist. EARS-format requirements
plug directly into `spec-miner`-style docs and `code-reviewer` checks.

**Try it**
```
We want to add team workspaces to our SaaS. Forge the feature — goal,
must-have vs nice-to-have requirements, EARS-format spec, and a build
order I can hand to one engineer for 3 weeks.
```

---

---

## 4. code-reviewer

Reads code like a strict senior engineer and produces a structured review
with prioritized, actionable feedback.

**Use when**
- Reviewing a PR or diff before merge
- Auditing inherited code or freelancer/AI-generated code
- Looking for security issues (SQLi, XSS, insecure deserialization)
- Hunting for N+1 queries, dead code, poor naming, leaky abstractions

**Trigger phrases**
> "review this PR", "code review", "look at this diff", "is this code OK to ship",
> "find bugs in `<file>`", "check this for security issues"

**Output** — Categorized report: 🔴 Critical, 🟡 Important, 🔵 Suggestion,
each with file:line, explanation, and a suggested fix.

**Try it**
```
Review the changes on this branch as a strict senior engineer. Flag
critical issues first.
```

---

## 5. playwright-skill

50+ Playwright reference guides covering selectors, fixtures, page objects,
network mocking, auth, visual regression, accessibility, API testing,
CI/CD, and migration from Cypress/Selenium.

**Use when**
- Writing or fixing Playwright tests
- Setting up Playwright in CI (GitHub Actions, GitLab, Docker)
- Migrating from Cypress or Selenium
- Debugging flaky tests, slow tests, or auth setup

**Trigger phrases**
> "write a Playwright test for…", "fix this flaky test", "set up Playwright
> in CI", "migrate from Cypress", "page object for the login flow"

**Subfolders** — `core/`, `ci/`, `pom/`, `migration/`, `playwright-cli/`.
Claude loads the specific guide that matches the task instead of the
whole skill.

**Try it**
```
Write a Playwright test that fills the contact form on /contact and
asserts the success toast. TypeScript, baseURL from config, no
hardcoded waits.
```

---

## 6. rag-architect

Designs and implements production-grade RAG: chunking, embeddings, vector
stores, hybrid search, reranking, and retrieval evaluation.

**Use when**
- Building a support/sales bot grounded in your docs
- Designing a knowledge base over PDFs, Confluence, Notion, tickets
- Choosing between Pinecone / Weaviate / pgvector / Qdrant / Chroma
- Debugging poor retrieval quality (low recall, off-topic answers)

**Trigger phrases**
> "build a RAG system", "vector search over our docs", "which embedding
> model", "chunking strategy for…", "retrieval is returning garbage"

**Reference files loaded on demand** — `chunking-strategies.md`,
`embedding-models.md`, `vector-databases.md`, `retrieval-optimization.md`,
`rag-evaluation.md`.

**Try it**
```
Design a RAG pipeline for a customer-support assistant over our refund
policy PDFs and product FAQs. Latency budget 800ms, ~50k chunks.
Recommend embeddings + vector DB + chunking strategy.
```

---

## 7. the-fool

Critique mode. The court jester who stress-tests ideas before you commit.
Five modes: devil's advocate, pre-mortem, red team, Socratic, evidence
audit.

**Use when**
- An idea, plan, or architecture feels "obviously right" — and that's
  the moment to poke it
- Choosing a tech, vendor, or strategy before locking in
- Pre-mortem: "imagine this fails in 6 months — why?"
- Auditing whether evidence actually supports the conclusion you reached

**Trigger phrases**
> "play the fool", "devil's advocate", "stress test this", "poke holes",
> "what could go wrong", "red team", "pre-mortem", "test my assumptions"

**How it works** — Restates your position steelmanned, asks which of the
5 modes to run, then surfaces the 3–5 strongest challenges and waits for
your reply before synthesizing.

**Try it**
```
Play the fool on this plan: we're going to replace our internal admin
panel with a Retool app over the next 4 weeks.
```

---

## 8. spec-miner

Reverse-engineers a specification out of a codebase you didn't write.
Two perspectives: **Arch Hat** for system structure, **QA Hat** for
observable behavior and edge cases. Outputs in EARS format.

**Use when**
- Inherited a project from a previous contractor with zero docs
- Onboarding to a large unfamiliar repo
- Planning a refactor or rewrite of legacy code
- Extracting an API contract from the implementation

**Trigger phrases**
> "reverse engineer", "old codebase", "no docs", "figure out how this
> works", "inherited project", "legacy analysis", "code archaeology",
> "undocumented features"

**Reference files** — `analysis-process.md`, `analysis-checklist.md`,
`ears-format.md`, `specification-template.md`.

**Try it**
```
Spec-mine the `apps/api` folder. I just inherited this and need a
one-page architecture overview plus the public HTTP contract.
```

---

## How invocation works

1. **Automatic** — When you describe a task, Claude scans skill
   descriptions and loads the matching one. Most of the time you don't
   name it.
2. **Explicit slash** — Type `/code-reviewer`, `/the-fool`, etc., to
   force invocation.
3. **Combined** — Chain skills: `spec-miner` to extract a spec, then
   `the-fool` to red-team it, then `code-reviewer` on the diff that
   implements it.

## Updating

These skills came from upstream repos. To pull updates:

```bash
cd /tmp && rm -rf jeffallan-skills testdino-playwright almogbaku-debug
git clone --depth 1 https://github.com/Jeffallan/claude-skills.git jeffallan-skills
git clone --depth 1 https://github.com/testdino-hq/playwright-skill.git testdino-playwright
git clone --depth 1 https://github.com/AlmogBaku/debug-skill.git almogbaku-debug

for s in spec-miner the-fool rag-architect code-reviewer feature-forge secure-code-guardian; do
  rm -rf ~/.claude/skills/$s
  cp -r /tmp/jeffallan-skills/skills/$s ~/.claude/skills/$s
done

rm -rf ~/.claude/skills/playwright-skill /tmp/testdino-playwright/.git
cp -r /tmp/testdino-playwright ~/.claude/skills/playwright-skill

rm -rf ~/.claude/skills/debugging-code
cp -r /tmp/almogbaku-debug/skills/debugging-code ~/.claude/skills/debugging-code
```
