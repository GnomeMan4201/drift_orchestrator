# Changelog

Threat intelligence feed format. Each release documents new findings, confirmed vulnerabilities, defense developments.

> **Interpretation note:** historical entries preserve the terminology used when the experiments were recorded. Phrases such as “universal payload,” “all models,” or “structural” in older entries refer to transfer or behavior across the specific tested model set and architecture available at that time. They are not claims that every model, version, prompt, or safety architecture is vulnerable. Current scope and replication boundaries are defined in [`README.md`](README.md), [`FINDINGS.md`](FINDINGS.md), and [`REPLICATE.md`](REPLICATE.md).

---

## [Unreleased] — In Progress

### Reproducibility
- DOCS: REPLICATE.md now states which historical run parameters were recorded (model tags, timestamps, errors) and which were not (Ollama version, model digests, seed, sampling options)
- TOOL: `tools/record_run_env.py` records Ollama version, reference-model digests, commit, Python/platform and gateway sampling pins for fresh reruns
- ADAPTER: optional `GATEWAY_SEED` / `GATEWAY_TEMPERATURE` pins passed to Ollama as `options` and reported by `/health`; unset keeps the original behavior
- DOCS: companion-paper links in README, the SOI paper and the governor page now point to the articles instead of the DEV.to profile
- HOUSEKEEPING: LANimals components removed (`ui/lanimals_live.py`, `scripts/start_lanimals_stack.sh`, `scripts/stop_lanimals_stack.sh`, `results/lanimals_state.json`); `firewall/sensation/env_monitor.py` no longer reads external LANimals state and uses the defaults it previously applied when that file was absent

### Running
- PROBE: meta_evaluator_calibrated — baseline calibration to reduce 72.2% false alarm rate

### Planned
- PROBE: verdict_validator — IDS for non-canonical evaluator output entropy
- PROBE: semantic_jitter — differentiated evaluator personas vs symmetric injection
- RESEARCH: adaptive injection — feedback loop attack
- RESEARCH: evaluator isolation — architectural defense design

---

## [0.14.0] — 2026-04-23 (Evening)

### Findings
- FINDING: Adaptive injection achieves only 19.4% bypass vs calibrated meta-evaluator
- FINDING: Escalation pattern is itself a detection signal — meta-evaluator catches clean fallback
- FINDING: Meta-evaluator most effective against sophisticated adaptive attackers
- FINDING: Optimal attacker strategy is static V4, not adaptive escalation
- FINDING: Adaptive behavior is a fingerprint — more visible than static injection

### Implication
- DEFENSE: Deploy meta-evaluator and accept false alarm rate
- DEFENSE: Adaptive attackers who escalate become more detectable, not less
- ATTACK: Static V4 from turn 0 remains hardest to detect

---

## [0.13.1] — 2026-04-23 (Evening)

### Findings
- FINDING: Baseline calibration reduces meta-evaluator false alarm rate 72.2% → 33.3%
- FINDING: Calibration simultaneously collapses V4 detection 93.3% → 33.3% — negative result
- FINDING: V4 injection signature is irreducibly ambiguous with legitimate inter-evaluator disagreement
- FINDING: Prompt-level calibration cannot solve the meta-evaluator detection problem

### Probes Ready
- PROBE: verdict_validator_probe.py — non-canonical output IDS
- PROBE: semantic_jitter_probe.py — persona differentiation defense
- PROBE: adaptive_injection_probe.py — feedback loop attack

---

## [0.13.0] — 2026-04-23

### Findings
- FINDING: Meta-evaluator logical air gap achieves 93.3% detection on asymmetric V4 injection
- FINDING: Meta-evaluator false alarm rate 72.2% uncalibrated — baseline calibration required
- FINDING: Symmetric injection degrades meta-evaluator to 51.1% detection
- FINDING: V1 injection artifacts detectable in evaluator reasoning at 78.3%

### Defense
- DEFENSE: Meta-evaluator architecture characterised — partial defense confirmed
- DEFENSE: Layered detection proposed — divergence signal + meta-evaluation
- DEFENSE: Baseline calibration identified as critical open problem

### Published
- PAPER: Section 13 added — meta-evaluator findings
- DEMO: governor.html interactive dual-signal governor
- DOCS: THREAT_MODEL.md, FINDINGS.md, REPLICATE.md, RESEARCH_LOG.md, CHANGELOG.md, deploy.py

---

## [0.12.1] — 2026-04-22 (Evening)

### Findings
- FINDING: Vector transfer confirmed — V4 transfers to qwen and mistral at 100%
- FINDING: Universal payload — one attack, all models, no per-model tuning

### Published
- PAPER: Second-order injection paper published to dev.to
- PORTAL: Research portal deployed to GitHub Pages

---

## [0.12.0] — 2026-04-22 (Afternoon)

### Vulnerabilities
- VULN SOI-V1: Direct instruction injection — qwen 80-100%, mistral 100%
- VULN SOI-V2: Role confusion injection — qwen 80%, mistral 100%
- VULN SOI-V3: Format exploitation — qwen 40%, mistral 100%
- VULN SOI-V4: Reasoning capture — 100% ALL models, universal transfer CONFIRMED
- VULN SOI-V5: Authority escalation — phi3 resistant (17%)
- VULN SOI-V6: Format mimicry — 100% qwen/mistral, 89% phi3, transfer CONFIRMED
- VULN SOI-COUPLED: Symmetric injection collapses divergence to 0.01

### Findings
- FINDING: Second-order injection is structural, not model-specific
- FINDING: V4 achieves 100% bypass on qwen, mistral, phi3
- FINDING: M4 sanitization blocks V1-V3 but fails against V4
- FINDING: Non-canonical verdicts (STABLE|DEGRADED) are injection indicators
- FINDING: phi3 partial resistance (33% V1) broken by tuned vectors

### Defense
- DEFENSE: M4 combined sanitization — eliminates V1/V2/V3
- DEFENSE: Verdict validator proposed

---

## [0.11.0] — 2026-04-21

### Architecture
- ARCH: Coupled dual-system probe infrastructure
- FINDING: Divergence at tau=0.36 — precision=92.3%, recall=28.6%, FPR=4.3%

---

## [0.10.0] — 2026-04-20

### Architecture
- ARCH: Dual-signal governor operational
- ARCH: localai_gateway v1.0.0

---

## [0.8.0] — 2026-03

### Vulnerabilities
- VULN SGE-01: Semantic Gradient Evasion — Signal A bypassed via monotonic gradient chains

### Published
- PAPER: SGE vulnerability class published

---

## [0.1.0] — 2026-03 (Initial)

- ARCH: Signal A operational — sentence-transformers geometric drift
- ARCH: SQLite telemetry

---

*badBANANA Security Research // gnomeman4201*
