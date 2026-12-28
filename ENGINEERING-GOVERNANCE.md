# Chariot Engineering Governance

**Document ID:** CH-GOV-001  
**Status:** Accepted — project owner authorized establishment of engineering governance  
**Revision:** 1.0 — governance baseline  
**Scope:** chariot-ai-dev repositories and Chariot integration activities.

## 1. Engineering intent

Chariot is being established as an independently governed powered-wheelchair engineering project. The prototype is valuable evidence and reusable source, but it is not the authoritative product specification. Establish system definition, requirements, architecture, safety and verification before promoting prototype implementation.

The project owner is the decision authority. Git is the common source of truth for approved technical artifacts. Chat discussions, agent-local memory and unreleased prototype experiments are not normative. The engineering lifecycle must preserve traceability from a problem or requirement to a design decision, implementation and verified evidence.

## 2. Roles and responsibilities

| Role | Primary responsibility | Boundaries |
|---|---|---|
| Project owner | Product scope, approval, prioritization, risk acceptance and release decisions | Final authority; no AI agent may accept risk or authorize physical operation for the owner |
| ChatGPT (project) | System engineering, architecture, requirements, design/ADR proposals, evidence review and coordination | Do not assume prototype claims are verified or substitute for human safety approval |
| Codex (PC) | Repository layout, engineering governance, documentation, traceability, dependency/migration coordination | Maintain the shared source of truth; do not make competing implementation/build changes without an explicit assignment |
| Claude Code / Opus (PC) | Code investigation, firmware/software implementation, builds, simulation, testing and reproducible evidence | Implement against agreed requirements/contracts; surface design changes and report observed results; do not silently redefine architecture |
| Reviewers | Review scope, evidence, interfaces, consistency, safety and readiness | Report unresolved issues; approval only within delegated scope |

A role assignment is not permission to change public visibility, delete history, reflash live hardware, start physical motion or deploy human-carrying software. Those require specific project-owner authorization and appropriate independent safety verification.

## 3. Source-of-truth hierarchy

- `.github`: organization-wide governance, conventions and contribution templates.
- `chariot-docs`: system definition, requirements, architecture, interfaces, design, ADRs, safety, verification and deployment documentation. Research is historical evidence and non-normative.
- `chariot`: integration manifest, configuration, exact dependency revisions, integration tooling and system-level verification assets as approved.
- `chariot-skills`: agent workflows and project-specific skills referencing approved governance and documentation.
- Component repositories: source, local design details, component tests and evidence; boundaries follow the approved architecture and migration plan.
- Existing external projects: pin known revisions after review rather than silently fork or duplicate.

Use relative/document links and exact repo/commit references. If a chat makes a decision, capture it in Git as a proposed/accepted ADR or relevant requirement; do not promote it solely because an agent asserted it. Research source: [research archive](https://github.com/chariot-ai-dev/chariot-docs/tree/main/research).

## 4. Document control

Each authoritative document must identify scope, owner, status, revision and references. Proposed hierarchy: system definition → requirements → architecture/interface contracts → design → implementation → verification evidence. Safety constraints and verification requirements must be explicit, not implicit in design prose. ADRs capture context, options, decision, rationale, consequences and status. Status must distinguish proposed, accepted, superseded and rejected; historical source material also distinguishes reported, observed, estimated and measured.

Use stable identifiers for formal requirements and decisions (exact naming scheme to be ratified). Trace requirements to implementation and verification; changed requirements or interfaces trigger explicit impact analysis. Research preserves provenance and limitations, never overwritten by newer claims. Do not mix external references with unverified project facts. Conflicts are escalated; do not invent hardware numbers, current branches, measured performance or pass results.

## 5. Repository and agent working rules

- A task has one responsible actor, named scope, owner/reviewer and acceptance evidence. Work goes through a subject on `main`, without pull requests; review is a subject step on exact commits (owner, 2026-12-28).
- When Codex and Claude work concurrently, use separate checkouts. Coordinate exclusive ownership of edited files; no concurrent writes to the same working tree, branch or large integration change.
- Agent working knowledge lives in one place: the `chariot` skill in chariot-skills. No per-repository AGENTS.md or CLAUDE.md (owner, 2026-12-28).
- Keep main as the reviewed integration baseline. Propose branch protection and required checks separately; do not claim they are configured yet.
- Commit source and documentation, not generated bazel symlinks, compiled binaries or packages. Store released build outputs/test artifacts under identifiable versions with integrity checks and provenance.
- Exact dependency pins should identify repository and commit; one master lock file (proposed sources.lock.json), not floating development branches or implicit sibling checkouts. Define lock schema and transition plan after surveying existing architecture.
- Preserve prototype Git history, identify stale clones/unpushed work, review consumers and licenses, validate each migration before leaving redirect/archive pointers. No destructive history rewrites or repository transfers without owner approval.
- Keep repositories private initially. Review secrets, upstream code, datasets, model weights, derivatives and third-party rights before publishing; do not include credentials in documentation or commits.

## 6. Change and evidence workflow

1. Open a scoped task with traceable requirement/design reference or identify the issue requiring a decision.
2. Collect current code/config/hardware/test evidence. Mark gaps instead of assuming.
3. For architecture/interface/behavior/hardware changes, write a design proposal or ADR before implementation; obtain review at appropriate scope.
4. Assigned actor develops in a separate branch/worktree. Record changed files, dependency impact, reproducibility steps and limitations.
5. Verify in supported environments, retain logs/test scope, config, versions and exact source revisions. Review design conformance and test evidence. A reported test count is not a safety claim.
6. Merge the reviewed change; update requirements, interface docs, lock/config and relevant research/decision links. No silent promotion of experiments into the production baseline.

## 7. Safety and verification governance

Chariot is intended to involve a person-carrying mobility platform. Treat motion, motor authorization, braking/stop behavior, control priority, sensor failure and stale data, power and fault handling, perception uncertainty and operating-domain limits as safety-critical concerns. Independent human review and a documented hazard/risk process are needed before any use with a passenger or public deployment. Do not make claims of safety compliance, certification, reliability or accessibility based on a simulator, prototype or language model. Establish the applicable standards and regulatory scope with qualified review before making compliance claims.

Maintain staged verification: static/code/unit checks → reproducible simulation/SITL → controlled HIL/bench → specifically authorized controlled hardware tests → separately approved deployment. Simulated perception and a transform-based actor do not validate real collision or stopping behavior. Define stage-specific acceptance criteria and failure handling before running tests. Physical motion requires project-owner authorization and suitable safety controls; agents do not autonomously operate the chair. Document as-built hardware, calibration and versions.

## 8. Immediate bootstrap actions

- Preserve historical research and source inventory in chariot-docs/research (started).
- Obtain the [read-only Opus evidence survey](https://github.com/chariot-ai-dev/chariot-docs/blob/main/research/opus-evidence-survey-request.md), missing original conversation/diagram export, local configuration artifacts, and the original SURROUND-VIEW/TERRAIN-MEMORY/SEMANTIC-PLAN research files.
- Governance baseline accepted by the owner; establish shared repository instructions and review detailed document/ADR conventions as an evolving, separately controlled policy.
- Prepare the Chariot System Definition and operational concept from evidence, with intended use, system boundary, test/operating assumptions and safety scope.
- Establish requirements, architecture, interface ownership, dependency locking and migration plan. This governance baseline does not authorize prototype code migration, architecture acceptance or physical deployment.
