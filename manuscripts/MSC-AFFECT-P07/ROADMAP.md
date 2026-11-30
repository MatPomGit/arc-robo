# ROADMAP — MSC-AFFECT-P07

Plan skonsolidowany z treści Issues (2026-11-30). [Protokół](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; poniższe checklisty są migawką zakresu, nie niezależną kolejką. Przed wykonaniem sprawdzić aktualne komentarze, PR i dowody. Status wykonania: NOT_VERIFIED; nie zamykać etapów na podstawie samego planu. Ścieżki nowych raportów przy manuskrypcie w results/; kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Historyczne odnośniki zachowane wyłącznie jako proweniencja, nie polecenie pracy w starym repozytorium. Wymagania naukowe nie zostały zatwierdzone na nowo. Następne zadanie: pierwsze nieukończone M0–M6 po sprawdzeniu zależności i zgód.

## Zakres i bramki · [#24](https://github.com/MatPomGit/arc-robo/issues/24)

**Publication track P07.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P07-safe-hri.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
ROS 2/Gazebo simulation first, no physical-robot safety claim; Leap/webcam, Tobii 5 gaming only under approved licence, no data capture.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Define simulated scene and safety invariants
- [ ] JRA-2: Implement unimodal/multimodal intent request interface
- [ ] JRA-3: Implement independent safety governor and fault trials
- [ ] JRA-4: Reproduce constraints/latency and manuscript

### Acceptance / G0–G4 publication gates
Zero defined simulated safety violations, independent deterministic safety supervisor, watchdog and fault injection; baseline comparisons.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#25](https://github.com/MatPomGit/arc-robo/issues/25)

### Paper milestone P07-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24) · **Protocol:** [study.md](study.md)
**Scope:** multimodal intent-gated ROS 2/Gazebo robot teleoperation with deterministic safety supervisor. **Prospective local participants:** simulation N=0; N=1–3 operators optional.
**Priority:** P0 critical foundation.

**Objective:** Audit HRI intent and safety supervisor novelty/overlap.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Review gesture/gaze/hand multimodal intent and robot safety controls
- [ ] Audit overlap with arc-hri-safety, documenting own unique contribution and reused code
- [ ] Confirm simulation environment, robot model and system constraints; no physical hardware needed
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P07-evidence.md` and overlap matrix. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Distinct intent-conditioned interface contribution, safety mechanism not duplicated publication.

### Dependencies
Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) Leap/webcam permissions, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event times, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics if human tests; compatible with arc-hri-safety but avoid duplicate scientific claims.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#26](https://github.com/MatPomGit/arc-robo/issues/26)

### Paper milestone P07-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24) · **Protocol:** [study.md](study.md)
**Scope:** multimodal intent-gated ROS 2/Gazebo robot teleoperation with deterministic safety supervisor. **Prospective local participants:** simulation N=0; N=1–3 operators optional.
**Priority:** P0 critical foundation.

**Objective:** Pre-register deterministic safety invariants and metrics.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Specify model/task, human boundary, obstacle zones, speed/acceleration caps and command TTL
- [ ] Freeze abort latency, collision constraint failures, throughput, near misses and system p99
- [ ] Define fail-closed behavior for lost tracking, ambiguous commands, watchdog and e-stop
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and formal invariant tests. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Testable robot limits and independent supervisory safety authority established.

### Dependencies
Previous publication gate P07-M0 (tracked in this paper's epic). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) Leap/webcam permissions, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event times, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics if human tests; compatible with arc-hri-safety but avoid duplicate scientific claims.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#27](https://github.com/MatPomGit/arc-robo/issues/27)

**Publication:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24). **Milestone:** P07-M2, reproducible data/instrument layer. **Depends on:** [Issue 26](https://github.com/MatPomGit/arc-robo/issues/26) (M1) and common [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) where relevant.

### Implementation (each checkbox a reviewable JRA)
- [ ] Define supported simulator/ROS versions, robot model, environment and preconfigured tasks
- [ ] Expose gesture/head-direction/scripted intent as request messages, never direct motor commands
- [ ] Implement independent distance, speed, acceleration and watchdog telemetry plus deterministic simulation fixtures
- [ ] Add user-run commands, reproducible QA and local tests to a focused PR

### Deliverables
Versioned code and test fixtures in `src/`, `tests/`, `configs/` or `apps/` and a results/QA design in `results/P07-data-qa.md`.

### Acceptance / go-no-go
Launchable safe simulation with emergency-stop test, no physical robot actuation or licensing workarounds. Document provenance, measured (not assumed) sensor compatibility, time semantics and missingness. Only approved, licensed sources; N<=3 prospective staff; never commit sensitive raw signals. No paid dependencies. **Do not close with documentation alone where working software is required.**

## M3 · [#28](https://github.com/MatPomGit/arc-robo/issues/28)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24). **Milestone:** P07-M3 (frozen engineering baselines). **Prerequisite:** [Issue 27](https://github.com/MatPomGit/arc-robo/issues/27) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Create keyboard/manual, gesture-only, and visual-direction/scripted command benchmarks
- [ ] Run on equal ROS 2/Gazebo scenes with safety supervisor active for all policies
- [ ] Profile task completion, command ambiguity, constraint monitor and p99 loop delay
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P07-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Comparable safe baseline runs with deterministic seeds and zero bypass paths. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#29](https://github.com/MatPomGit/arc-robo/issues/29)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24). **Milestone:** P07-M4 (original technical contribution). **Depends on:** [Issue 28](https://github.com/MatPomGit/arc-robo/issues/28) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Fuse gesture and visual direction intent as non-actuating requests with confidence
- [ ] Implement speed/distance watchdog, deadman mode and emergency stop as independent supervisor
- [ ] Prove all inferencer outputs transit governor; block unverified physical actuation
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P07-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** Constraints enforced under contradictory/missing commands, with tested independent safety path. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#30](https://github.com/MatPomGit/arc-robo/issues/30)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24). **Milestone:** P07-M5 (validation, ablations and research gates). **Depends on:** [Issue 29](https://github.com/MatPomGit/arc-robo/issues/29) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Test conflicting gestures, tracking dropout, delayed/wrong timestamp, reconnection and operator emergency stop
- [ ] Benchmark against manual/unimodal controllers under same robot constraints and scenarios
- [ ] Report safety violations/near misses, abort time and p99 latency; repeat seeds
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P07-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Zero violations for formal simulated safety constraints; physical robot certification not claimed. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#31](https://github.com/MatPomGit/arc-robo/issues/31)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-robo/issues/24). **Milestone:** P07-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 30](https://github.com/MatPomGit/arc-robo/issues/30) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Document simulated ROS 2/Gazebo robot environment, formal governor and command TTL
- [ ] Provide fault matrix, abort-latency/constraint traces, multimodal vs unimodal baselines
- [ ] Audit novelty versus arc-hri-safety and explicitly separate simulated from physical-robot claims
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P07-reproducibility.md`, `results/P07-evidence.md`.

**Acceptance:** Simulation-only safety evidence clearly described; no robot safety certification. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
