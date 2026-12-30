<!-- showcase:banner:start -->
<p align="center">
  <img src="docs/images/banner.png" alt="agentic-delivery-skill by CompleteTech LLC" width="100%">
</p>
<!-- showcase:banner:end -->

<!-- showcase:nav:start -->
**CompleteTech LLC Skills** · [Start here](ONBOARDING.md) · [Agent instructions](SKILL.md) · [Skill library](https://github.com/CompleteTech-Skills/agentic-services-orchestrator-skill/blob/main/references/skill-family.md) · [Contributing](CONTRIBUTING.md)
<!-- showcase:nav:end -->

<div align="center">

# Agentic Delivery Skill

<!-- showcase:badges:start -->
![Language Python](https://img.shields.io/badge/language-Python-1E3A8A)
![Agent skill](https://img.shields.io/badge/agent%20skill-Claude%20%7C%20Codex-005ADD)
![License MIT](https://img.shields.io/badge/license-MIT-64748B)
<!-- showcase:badges:end -->

<!-- showcase:tagline:start -->
<!-- showcase:tagline:generated sha256=70be1c4e13eaf2e8676ecb3fe901eb80b598032b0c73ab1be6dc38e5ab5725ba -->
**Create branded CompleteTech LLC delivery execution PDFs (kickoff, status, evaluation, launch readiness, handoff) for agentic pilots.**
<!-- showcase:tagline:end -->

</div>

---

A CompleteTech LLC Codex skill for creating delivery execution artifacts after an agentic development proposal/SOW or contract is approved.

## About

Part of the CompleteTech LLC agentic services skill library. This skill supports approved-scope execution from kickoff through evaluation, launch, support, handoff, and closeout.

## OpenClaw / ClawHub Metadata

- Skill key: `agentic-delivery-skill`
- Version: `1.0.9`
- Homepage: https://github.com/CompleteTech-Skills/agentic-delivery-skill
- README: https://github.com/CompleteTech-Skills/agentic-delivery-skill#readme
- Runtime binaries: `python3`
- Python packages: `reportlab==4.5.1`, `pyyaml==6.0.3` (optional PNG preview: `pypdfium2==5.8.0`, `pillow==13.0.0`)
- Intended registry/discovery tags: `latest`, `completetech`, `codex-skill`, `agentic-development`, `agentic-workflows`, `delivery`, `project-management`, `handoff`, `pdf`, `pdf-generator`
- License: repository code, templates, and documentation use MIT (see `LICENSE`). ClawHub publishes skills under MIT-0. The repository is prepared for ClawHub publishing and is not yet published (see `CLAW_HUB_PUBLISHING.md`).
- Brand assets: CompleteTech LLC names, logos, seals, and brand assets are reserved; see `BRAND_ASSETS.md`.

## Workflow Diagram

Source: [assets/diagrams/workflow.mmd](assets/diagrams/workflow.mmd).


```mermaid
flowchart LR
  A[Approved scope] --> B[Kickoff and access]
  B --> C[Project controls]
  C --> D[Prototype and evaluation]
  D --> E{Acceptance ready?}
  E -->|No| F[Remediation and change control]
  F --> C
  E -->|Yes| G[Launch, support, and handoff]
  classDef source fill:#eef6ff,stroke:#3778c2,color:#102a43;
  classDef gate fill:#fff7e6,stroke:#c97a12,color:#3d2600;
  classDef output fill:#eefaf0,stroke:#2f8f46,color:#12351d;
  class A,B,C,D source;
  class E gate;
  class F,G output;
```

## What It Does

- Selects the right delivery artifact by operational event.
- Drafts kickoff agendas, access checklists, project plans, milestone trackers, status updates, decision logs, risk/issue logs, change requests, prototype reviews, evaluation reports, acceptance packets, launch readiness checks, monitoring plans, support plans, handoff docs, runbooks, quickstarts, closeout summaries, and escalation procedures.
- Helps run the engagement cleanly and feeds verified delivery facts back into proposal, contract, invoice, email, discovery, and certificate workflows.
- Renders selected catalog templates as Markdown and branded PDF, with optional PNG previews.
- Keeps delivery focused on practical, bounded agentic workflow implementation with human approval gates, evaluation evidence, logs, monitoring, documentation, support, and handoff.

## Contents

- `SKILL.md` - operating instructions and artifact-selection guide.
- `references/delivery-catalog.md` - reusable delivery/execution artifact templates.
- `references/use-case-decision-table.md` - quick guide for choosing the right artifact.
- `references/delivery-lifecycle.md` - flow from kickoff through support and closeout.
- `references/delivery-positioning.md` - CompleteTech LLC delivery language and guardrails.
- `scripts/render_delivery.py` - deterministic template listing and rendering helper.
- `scripts/render_pdf.py` - branded CompleteTech PDF generator (Markdown -> PDF + optional PNG preview).
- `references/template-index.json` - template IDs with their stage and type, read by `render_delivery.py`.
- `assets/examples/` - committed demonstration artifacts: Markdown, PDF, DOCX, and PNG preview.
- `scripts/validate_quality.py` - local quality gates: lint, parsing, diagrams, smoke tests, and the ClawHub bundle check.
- `tests/test_package_contract.py` - package contract regression tests.
- `requirements.txt` - Python dependencies for branded PDF rendering.

## Quick Start

```bash
pip install -r requirements.txt
python3 scripts/render_delivery.py --list
python3 scripts/render_delivery.py \
  --template kickoff-agenda \
  --var client_name=Acme \
  --var workflow="support triage"
```

Rendered artifacts are drafts. Replace placeholders with verified client, scope, schedule, approval, risk, test, support, and handoff details before use.

The catalog renderer reads templates from `references/delivery-catalog.md` and `references/template-index.json`. Use `--no-pdf` to print Markdown without rendering a PDF. PDF output requires `reportlab`; without it, the renderer prints the Markdown and skips the PDF. PNG previews also require `pypdfium2` and `pillow`.

## Example

Preview: [Launch Readiness Checklist PNG](assets/examples/example.png).

Example files: [Markdown](assets/examples/example.md) · [PDF](assets/examples/example.pdf) · [DOCX](assets/examples/example.docx).

**Delivery artifact: Northwind Trading Co. — launch readiness for the pilot**

- Evaluation evidence: 93.4% routing accuracy, 4.3/5 reply quality, 0/42 prompt-injection actions.
- Operational readiness: logging, misclassification register, and rollback documented.
- Open items and approval gates tracked before the acceptance demonstration.
- Launch blocked until security signoff and sponsor go/no-go are recorded.

Generate it in one command (branded PDF + Markdown):

```bash
pip install -r requirements.txt
python3 scripts/render_delivery.py --template launch-readiness-checklist \
  --out assets/examples/example.pdf --png assets/examples/example.png \
  --markdown-out assets/examples/example.md \
  --logo assets/logo.png --title "Launch Readiness Checklist" --doc-type "DELIVERY ARTIFACT" \
  --subtitle "Northwind Trading Co. — Support Email Triage Agent (Pilot)" --meta "DOCUMENT NO.=DEL-2026-0233" --meta "DATE=2026-06-12"
```

The committed `example.{md,pdf,png}` use curated, realistic demonstration data for the Northwind Trading Co. support-triage pilot; pass `--var key=value` to fill template placeholders with your own facts.

## Brand Notes

Use a direct, concrete, low-hype tone. Present delivery as practical bounded implementation: execute the approved scope, protect human approval gates, track decisions and risks, verify evaluation examples, document logs and monitoring, prepare reviewers/admins, manage change requests, confirm acceptance, and hand off cleanly. Do not invent client facts, approvals, test results, metrics, regulated-use assurances, legal claims, or production readiness.

## Runtime Permissions

| Capability | Boundary |
|---|---|
| Files read | Bundled templates, references, examples, `assets/logo.png`, and user-provided Markdown or variables. |
| Files written | Only selected `--out`, `--png`, `--markdown-out`, or default `output/` artifact paths. |
| Local commands | Delivery and PDF renderer entry points. |
| Not required | Network access, credential access, persistence, privilege escalation, destructive file operations, background services, or project-system API calls. |

## Network Boundary

This skill is local-only. It does not include outbound network helpers, callbacks, or any helper that posts delivery run metadata to an external service.

## License

Code, templates, and documentation are licensed under the MIT License. CompleteTech LLC names, logos, seals, and brand assets are reserved and are not licensed for reuse except to identify this project. See `LICENSE` and `BRAND_ASSETS.md`.

<!-- showcase:credit:start -->
<!-- generated-by: github-showcase-skill v=1.0.0 std=ct-std-v1 -->
<p align="center"><sub>README styled with <a href="https://github.com/CompleteTech-Skills/github-showcase-skill">github-showcase-skill</a> by CompleteTech LLC · <a href="https://github.com/CompleteTech-Skills/github-showcase-skill#quick-start">Get the skill</a></sub></p>
<!-- showcase:credit:end -->

<!-- showcase:footer:start -->
<p align="center">
  <a href="https://www.complete.tech">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/CompleteTech-Skills/github-showcase-skill/main/assets/brand/logo-dark.png">
      <img src="https://raw.githubusercontent.com/CompleteTech-Skills/github-showcase-skill/main/assets/brand/logo.png" alt="CompleteTech LLC" width="200">
    </picture>
  </a>
  <br>
  Built by <a href="https://www.complete.tech">CompleteTech LLC</a> · Innovation at Every Integration
</p>
<!-- showcase:footer:end -->
