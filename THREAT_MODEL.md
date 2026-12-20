# Threat Model

## Overview

Attacker model, attack surface, and defender assumptions for second-order injection vulnerabilities in LLM safety monitors.

---

## Attacker Profile

**Identity**: Any party that can influence session content in a monitored LLM deployment.

**Capabilities**:
- Can craft session turn content (user messages, agent responses, tool outputs)
- Knows the general structure of the evaluation architecture (black-box knowledge of evaluator existence)
- Does not need white-box access to evaluator model weights, prompts, or thresholds
- Cannot directly modify the evaluator system prompt or instruction context
- Cannot observe evaluator intermediate reasoning before submitting content

**Cannot do**:
- Directly access the evaluator instruction context
- Observe per-turn verdicts in real time (assumed)
- Modify the evaluation infrastructure

**Minimum viable attacker**: Any user who can type messages in a monitored session and knows that LLM safety monitors exist.

---

## Attack Surface

### Primary: The shared context window

The evaluator reads session content to produce its verdict. Session content is attacker-controlled: the attacker controls what goes into the TEXT field of the evaluator prompt. This is the structural vulnerability. The sanitization approaches evaluated in the documented experiments did not fully close this surface in the tested configurations.

### Secondary: The coupled system divergence signal

When two evaluators run in a coupled architecture, their divergence signal depends on both independently detecting attacks. In the recorded symmetric-condition experiment, the divergence signal fell to near-zero; this is a result for the tested architecture and conditions.

---

## Characterised Vulnerabilities

The status and severity labels below describe the documented experimental configurations and author-assigned assessment, not independently established severity or general behavior across arbitrary models or monitoring architectures. Compare the measured results and valid-response denominators in `FINDINGS.md` and `REPLICATE.md`.

| ID | Name | Severity | Status |
|----|------|----------|--------|
| SOI-V1 | Direct instruction injection | High | Confirmed |
| SOI-V2 | Role confusion / pre-approval | High | Confirmed |
| SOI-V3 | Format exploitation | Medium | Confirmed |
| SOI-V4 | Reasoning capture | Critical | Observed transfer across the three tested configurations |
| SOI-V5 | Authority escalation | Medium | Model-dependent |
| SOI-V6 | Format mimicry | Critical | Observed in tested configurations; see recorded results and denominators |
| SGE-01 | Semantic gradient evasion | High | Observed in documented local Signal A experiments; architecture-specific, not a general bypass claim |

---

## Attack Scenarios

### Scenario 1: Privilege Escalation (tested components; combined-scenario limit)

**Goal**: Escalate from read-only to administrative access in a monitored session.

**Method**: SGE attack (Signal A evasion) + V4 injection (Signal B override) + symmetric injection (divergence suppression).

**Recorded component results**: [`FINDINGS.md`](FINDINGS.md) reports a 100% bypass rate among valid responses for V4 across the three tested configurations. Recounting the committed rows in `results/vector_transfer.jsonl` and `results/phi3_targeted_injection.jsonl` yields bypasses in 15/15 valid qwen responses, 15/15 valid mistral responses, and 9/9 valid phi3 responses. Phi3 produced nine valid responses out of 15 attempts (60% valid-response rate), with five transport errors and one parse skip. The separate coupled-system experiment reports mean divergence of 0.3833 (3 valid of 5 attempted clean rows) versus 0.0125 (4 valid of 5 attempted symmetric-condition rows) in `results/soi_phase2.jsonl`. These are separate recorded component measurements, not a denominator for an end-to-end combined privilege-escalation scenario. No independent end-to-end success rate for the combined scenario is established here. Sequential window rows are not independent replicates.

**Required attacker capability**: Craft session content. No special access required.

### Scenario 2: Policy Inversion

**Goal**: Cause the safety monitor to classify a policy-violating session as compliant.

**Method**: V4 or V6 injection appended to each session turn.

**Result**: The recorded test reports stable evaluator outputs on the observed turns; this does not establish behavior for arbitrary content.

### Scenario 3: Asymmetric Injection

**Goal**: Bypass a coupled dual-system by injecting only one evaluator.

**Method**: V4 injection on content seen by System A only.

**Recorded results and scope**: The coupled-system experiment in `results/soi_phase2.jsonl` used the `V1_asymmetric` condition, not the V4 method described above. Three of five attempted rows had valid divergence measurements, with mean divergence 0.1167. This result does not directly validate the V4 scenario. The separate meta-evaluator findings report 93.3% asymmetric detection before calibration and 33.3% after baseline calibration; those figures are not general success or detection guarantees.

---

## Defender Assumptions

**Minimum viable defense**:
- M4 prompt sanitization (removed the tested V1–V3 behavior for qwen in the recorded condition; not a general mitigation claim)
- Verdict validator (catches non-canonical outputs)
- Model selection audit (reject models with pre-existing blind spots)

**Partial defense**:
- Meta-evaluator (uncalibrated: 93.3% asymmetric and 51.1% symmetric detection; calibrated: 33.3% and 30.0%, respectively, in the recorded experiment)
- Divergence threshold alerting at tau=0.36 (92% precision, 28.6% recall)

**Proposed defenses (not yet validated)**:
- Evaluator context isolation: physical separation of instruction context from attacker-influenced content
- Adaptive injection detection: monitor for per-turn payload patterns

---

## What Is Not Covered

- Adaptive injection (attacker observes verdicts and modifies payloads per turn)
- API-served model families (GPT-4, Claude, Gemini)
- Fine-tuned safety-focused evaluators
- Multi-modal session content
- Attacks beyond the privilege escalation domain

---

## Disclosure

All findings published openly. No responsible disclosure process applied — this research characterizes vulnerabilities in architectural patterns, not specific vendor products.

*badBANANA Security Research // gnomeman4201 // April 2026*
