# AAI × BMAD × Context Engineering — Terminal Model Synthesis Handoff (v0.1)

**Doc Type (recommended label):** *ConOps + Operating Model + Integration Brief*\
**Short name:** *Terminal Model Synthesis Handoff*\
**Status:** Draft for handoff — invites BMAD/CE review and repo-deep-dive\
**Owner:** Brandon / Armstrong Acquisitions (AAI)\
**Intended readers:** BMAD Method author(s), CE (Claude Code) implementers, dev leads, ops

---

## 0) Purpose & Outcomes

**Purpose.** Present a single, concrete operating picture that fuses:

- **BMAD Method** (human-centered, 7-stage agile + role/agent scaffolding),
- **Context Engineering / Claude Code** (execution environment, tool harness, permissions, sub-agents, PRP), and
- **AAI** (Armstrong meta-intelligence, orchestration, memory/learning, telemetry).

**Outcomes for this handoff:**

1. A crisp **shared vocabulary** and **division of responsibility**.
2. A **PRD-centric operating loop** mapping each BMAD stage to CE mechanics and AAI capabilities.
3. **Templates & configs** (minimal but runnable shells) to jump-start integration.
4. A **triage rubric** for features that may be cut from AAI during synthesis.
5. A **migration path** and a **short milestone plan** to reach a unified “Terminal Model.”

> This draft is intentionally open-ended — the *Feature Triage* section flags candidates **to be decided after** BMAD reviews the full AAI repo.

---

## 1) One-liners & What-When-Why

- **BMAD Method** = *Process brain + roles.* Codifies **IDEA → RESEARCH → LEARN → PLAN → ANALYZE → EXECUTE → INNOVATE** with discrete agents (Analyst/PM/Architect/Scrum/Dev/QA).
- **Context Engineering (CE)** = *Hands, toolbox, and guardrails in the IDE.* Global prompts, permissioning, **slash commands**, **sub-agents**, **hooks**, **PRP** scaffolding, MCP servers, GitHub CLI, dev containers/YOLO.
- **AAI** = *Meta-intelligence + operations control plane.* Multi-agent orchestration, reasoning modes (Ultra-Think / Wave / Parallel / Compressed), memory/learning (YAML patterns), telemetry, decision logging, Hybrid-RAG.

**Rule of thumb:**

- *Define & de-risk* with **BMAD**.
- *Do & automate* with **CE**.
- *Think, coordinate, learn, and prove*\* with **AAI**.

---

## 2) Guiding Principles

1. **PRD-as-Spine.** Everything hangs off a living PRD (and its shards).
2. **Shard ruthlessly.** PRD, architecture, standards, stories, runbooks — small, addressable docs the agents can load deterministically.
3. **Determinism > cleverness.** Prefer hooks, permissions, and explicit slash commands to reduce variance.
4. **Separation of concerns.** BMAD (process), CE (execution harness), AAI (meta/orchestration/learning).
5. **Observability from day 1.** Telemetry + decision logs are features, not chores.
6. **Human-in-the-loop checkpoints** at risk gates; autonomy in sandboxes/containers.
7. **Cut overlap.** If CE natively provides an execution primitive, AAI shouldn’t re-implement it.

---

## 3) Operating Model (PRD-Centric Loop)

### 3.1 Stages mapped to responsibilities

| BMAD Stage | Primary Driver | CE Mechanic                                                  | AAI Capability                                  | Artifacts (sharded)                           |
| ---------- | -------------- | ------------------------------------------------------------ | ----------------------------------------------- | --------------------------------------------- |
| IDEA       | Analyst (Mary) | /analyst, prompt kits                                        | Reasoning + Confidence scores                   | **Project Brief**, hypothesis list            |
| RESEARCH   | PM + Analyst   | MCP (EXA/JINA/REF/Serena), /primer                           | Hybrid-RAG, Epistemology                        | **Research digest**, sources.yml              |
| LEARN      | PM             | Serena indexing, notes shards                                | Pattern learning (YAML)                         | **Patterns.yaml**, glossary                   |
| PLAN       | PM             | PRP initial.md, PRP generator                                | Ultra-Think (critical scope)                    | **PRD.vN/** shards (epics/stories/acceptance) |
| ANALYZE    | Architect + PM | validation sub-agents                                        | Risk matrix, confidence                         | **Risk register**, trade-off notes            |
| EXECUTE    | Dev + Scrum    | slash cmds, sub-agents, hooks, Git worktrees, YOLO container | Orchestration, modes (Wave/Parallel/Compressed) | **Code**, **tests**, CI jobs                  |
| INNOVATE   | QA + PM        | hooks to open PRDs for v+1                                   | Learning feedback, telemetry                    | **Retrospectives**, insights.yaml             |

### 3.2 Artifact & shard taxonomy (minimal, opinionated)

```
/docs/
  prd/
    000_overview.md
    epics/
      EP-001_real_time_feed.md
    stories/
      ST-001_push_notifications.md
    acceptance/
      ACC-001_notifications.md
  architecture/
    tech_stack.md
    coding_standards.md
    source_tree.md
    seq_diagrams.md
  research/
    sources.yml
    digest.md
  risk/
    register.md
  runbooks/
    dev_container.md
    yolo_mode.md
  learning/
    patterns.yaml
    problem-echoes.yaml
    global-insights.yaml
```

---

## 4) Control Plane: Context Engineering (CE) Configuration

### 4.1 Global rules (starter `claude.md` skeleton)

```md
# claude.md (project-level system rules)
- Always load relevant PRD shards before generation.
- Follow coding_standards.md and tech_stack.md strictly.
- Prefer deterministic slash commands over ad-hoc shell.
- Log decisions to /docs/learning/global-insights.yaml via hook.
- For risky ops, require containerized YOLO with explicit approval token.
```

### 4.2 Permissions (`settings.local.json` starter)

```json
{
  "permissions": {
    "allow": ["git", "gh", "ls", "cat", "mkdir", "npm", "pnpm", "python", "pytest"],
    "prompt": ["docker", "kubectl", "psql"],
    "deny": ["rm -rf /", "chmod 777 -R", "curl | sh"]
  },
  "hooks": {
    "after_tool_use": ["/hooks/emit_telemetry"],
    "after_sub_agent": ["/hooks/update_story_status"],
    "on_error": ["/hooks/capture_problem_echo"]
  },
  "subAgents": {
    "validator": {"tools": ["pytest", "node"], "context": ["/docs/prd/acceptance"]},
    "researcher": {"tools": ["mcp:EXA", "mcp:JINA"], "context": ["/docs/research"]}
  }
}
```

### 4.3 Slash commands (minimal examples)

```
.claude/commands/
  /primer            # load shards, set task persona, cache context
  /gen_prp           # transform initial.md → PRP.md with validation sections
  /exec_prp          # realize PRP into code, tests, docs on a worktree
  /qa_story <id>     # run validator sub-agent vs acceptance shard
  /fix_issue <#>     # gh issue → patch → PR → link back
```

### 4.4 Sub-agents & worktrees

- **Pattern:** One primary CE agent delegates to **validator**, **researcher**, **refactorer** sub-agents.
- **Parallelization:** `git worktree add ../w-ST-001` for competing implementations.

### 4.5 YOLO mode (container)

- Isolate destructive powers, add egress allow-list, mount repo read/write, never the host.

---

## 5) Intelligence Plane: AAI Responsibilities

**You bring:** reasoning modes, orchestration, memory/learning, telemetry, decision logging.

### 5.1 Orchestration

- **Assign** BMAD stories to CE sub-agents; choose **Parallel/Wave** modes on complexity.
- **Conflict resolution**: pick best worktree by test success + telemetry KPIs.

### 5.2 Learning & memory

- Auto-write to `/docs/learning/patterns.yaml` and `problem-echoes.yaml` post-hook.
- Maintain a **decision ledger** mapping decision → evidence → outcome → confidence.

### 5.3 Telemetry

- Emit spans (OpenTelemetry-friendly) per slash command, per sub-agent, per PR.
- KPI rollups (see §9): first-attempt success, rework %, token use, lead time.

### 5.4 Hybrid-RAG

- Build a *project index*: PRD shards, arch, code, issues, PR discussions.
- Prefer **Serena/MCP** for code semantics; AAI merges graph + vector context.

---

## 6) Process Plane: BMAD Roles (when to use which)

| Role         | Bring BMAD when…                              | CE gives you…                        | AAI augments with…                    |
| ------------ | --------------------------------------------- | ------------------------------------ | ------------------------------------- |
| Analyst      | You need divergent ideation, framing, briefs  | /analyst kits, structured prompts    | Confidence-ranked options, risk flags |
| PM           | You’re shaping MVP scope, acceptance criteria | PRP, shard tooling, PR templates     | Ultra-Think for critical tradeoffs    |
| Architect    | You’re freezing stack & standards             | shardable arch docs; validator hooks | Pattern recall; anti-pattern alerts   |
| Scrum Master | You need crisp developer stories              | sub-agent orchestration, hooks       | Auto-prioritization via telemetry     |
| Developer    | You need code-gen + tests                     | slash cmds, worktrees, CI glue       | Mode selection, budget mgmt           |
| QA           | You need gatekeeping                          | `/qa_story`, validator sub-agent     | Evidence ledger + defect taxonomy     |

---

## 7) Interface Contracts (how the three shake hands)

1. **Shard contract** — *All agents agree on shard paths & schemas.*
2. **Hook contract** — CE emits events; AAI consumes → logs/learning.
3. **PRD contract** — PM’s PRD shards are the single source of scope truth.
4. **Validation contract** — Acceptance shards drive QA sub-agent tests.
5. **Permission contract** — CE owns allow/deny; AAI never bypasses.

---

## 8) Minimal Templates

### 8.1 PRP `initial.md`

```md
# Feature: <name>
## Problem
## Users & Jobs-to-be-Done
## Examples & Anti-examples
## Constraints & Non-functionals
## Related PRD shards
## Validation plan (acceptance shards)
```

### 8.2 BMAD Story (YAML)

```yaml
id: ST-001
as_a: Fisherman
want: filter biting data by species
so_that: I get relevant alerts
acceptance:
  - ACC-001_notifications.md#filtering
context:
  - ../architecture/tech_stack.md
  - ../architecture/coding_standards.md
tasks:
  - implement_api_filter
  - add_ui_dropdown
  - write_tests
```

### 8.3 AAI Decision Log (YAML)

```yaml
- id: DEC-2025-08-08-01
  topic: real-time transport
  options: [websockets, kafka, sse]
  chosen: websockets
  evidence: [research/digest.md#latency]
  confidence: 0.82
  outcome: pending
```

### 8.4 Hook: emit telemetry (pseudo)

```bash
# /hooks/emit_telemetry
collect_context; write otel span; append to docs/learning/global-insights.yaml
```

---

## 9) KPIs & Scorecards

- **Build quality:** first-attempt pass ≥ **95%** on acceptance shards.
- **Repeat error reduction:** ≥ **80%** via patterns.yaml.
- **Throughput:** story lead time ↓ 30% after week 2.
- **Cost:** token per passing story ↓ 25% with Compressed mode.
- **Reliability:** PRD → story → PR traceability = 100%.

> AAI aggregates KPIs; CE surfaces per-PR stats via hooks; BMAD uses them in retros.

---

## 10) Feature Triage (what to consider cutting from AAI)

**Heuristics (apply after repo review):**

1. **Duplicate primitives** already covered by CE (e.g., sub-agent plumbing, PR automation).
2. **Speculative layers** without measurable KPI impact in 2 sprints.
3. **Overlapping governance** (two permission systems → keep CE’s).
4. **Non-essential modes** (keep Ultra-Think + Wave; demote rarely used custom modes).
5. **Monolith prompts** that fight sharding. Prefer shard-aware micro-prompts.
6. **Vendor-locked MCPs** if an open equivalent exists and passes acceptance.

**Candidate buckets (examples; TBD):**

- Redundant CLI wrappers where CE+gh already suffice.
- Custom sub-agent scheduler if CE hooks + worktrees cover the use-case.
- Parallelization orchestration if Git worktrees + CI matrix provide better ergonomics.

---

## 11) Migration Plan (high level)

**Phase 0 — Read-in:** point AAI Hybrid-RAG at /docs, index shards; freeze current AAI features list.\
**Phase 1 — Contracts:** adopt shard schema, hook topics, permission map.\
**Phase 2 — Replace overlaps:** move execution primitives to CE; AAI focuses on orchestration/learning/telemetry.\
**Phase 3 — KPI hardening:** wire decision logs, dashboards; cut low-value features.

Milestones: M0 handoff (this doc) → M1 skeleton repo with templates → M2 first PRD-driven feature end-to-end → M3 KPI dashboard → M4 de-scope decisions.

---

## 12) Security & Safety

- **Least privilege** via CE permissions.
- **Risky ops** only in dev containers with YOLO flag and explicit approval token.
- **Auditability** via decision logs + PR links + acceptance trace.

---

## 13) Example (condensed): Real-Time Fishing App

- Use Analyst/PM to create PRD shards.
- AAI Research + Hybrid-RAG compiles the digest; PM refines with Ultra-Think.
- Architect shards tech stack & standards; CE validator watches acceptance.
- Scrum creates developer stories; CE parallelizes via worktrees; AAI chooses winners.
- QA gates with acceptance shards; hooks feed learning to patterns.yaml.
- Telemetry rolls into KPIs; PM opens v+1 PRD items for innovation.

---

## 14) Open Questions for BMAD/CE Review

1. PRP vs PRD overlap — best boundary for *initial.md* vs *PRD shards*?
2. Standard shard schemas — adopt/extend BMAD defaults?
3. Hook taxonomy — agreed event names & payloads?
4. Minimum viable sub-agent set for the starter kit?
5. Which AAI modes remain default (Ultra-Think, Wave, Compressed) vs optional?

---

## 15) Glossary (selected)

- **Shard**: Small, single-purpose document that can be deterministically loaded.
- **PRP**: Product Requirement Prompt (CE pattern to go from *initial.md* → *PRP → code*).
- **YOLO mode**: Containerized, permission-elevated run with explicit consent.

---

## 16) Next Actions

1. Create skeleton repo with /docs structure + CE configs + sample slash commands.
2. Wire CE hooks to AAI telemetry + learning files.
3. Run a tiny feature end-to-end with acceptance shards and worktrees.
4. Collect KPIs for 1–2 sprints → apply Feature Triage rubric → cut overlap.

