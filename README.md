# MiniMax Skills

[中文版](./README_zh.md)

> **Beta** — This project is under active development. Skills, APIs, and configuration formats may change without notice. We welcome feedback and contributions.

Development skills for AI coding agents. Plug into your favorite AI coding tool and get structured, production-quality guidance for frontend, fullstack, Android, iOS, and shader development.

## Skills

| Skill&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Description | Source |
|---------------------------------------|-------------|--------|
| `frontend-dev` | Full-stack frontend development combining premium UI design, cinematic animations (Framer Motion, GSAP), AI-generated media assets via MiniMax API (image, video, audio, music, TTS), persuasive copywriting (AIDA framework), and generative art (p5.js, Three.js, Canvas). Tech stack: React / Next.js, Tailwind CSS. | Official |
| `fullstack-dev` | Full-stack backend architecture and frontend-backend integration. REST API design, auth flows (JWT, session, OAuth), real-time features (SSE, WebSocket), database integration (SQL / NoSQL), production hardening, and release checklist. Guided workflow: requirements → architecture → implementation. | Official |
| `android-native-dev` | Android native application development with Material Design 3. Kotlin / Jetpack Compose, adaptive layouts, Gradle configuration, accessibility (WCAG), build troubleshooting, performance optimization, and motion system. | Official |
| `ios-application-dev` | iOS application development guide covering UIKit, SnapKit, and SwiftUI. Touch targets, safe areas, navigation patterns, Dynamic Type, Dark Mode, accessibility, collection views, and Apple HIG compliance. | Official |
| `flutter-dev` | Flutter cross-platform development covering widget patterns, Riverpod/Bloc state management, GoRouter navigation, performance optimization, and testing strategies. | Official |
| `react-native-dev` | React Native and Expo development guide covering components, styling, animations, navigation, state management, forms, networking, performance optimization, testing, native capabilities, and engineering (project structure, deployment, SDK upgrades, CI/CD). | Official |
| `shader-dev` | Comprehensive GLSL shader techniques for creating stunning visual effects — ray marching, SDF modeling, fluid simulation, particle systems, procedural generation, lighting, post-processing, and more. ShaderToy-compatible. | Official |
| `gif-sticker-maker` | Convert photos (people, pets, objects, logos) into 4 animated GIF stickers with captions. Funko Pop / Pop Mart style, powered by MiniMax Image & Video Generation API. | Official |
| `minimax-pdf` | Generate, fill, and reformat PDF documents with a token-based design system. CREATE polished PDFs from scratch (15 cover styles), FILL existing form fields, or REFORMAT documents into a new design. Print-ready output with typography and color derived from document type. | Official |
| `pptx-generator` | Generate, edit, and read PowerPoint presentations. Create from scratch with PptxGenJS (cover, TOC, content, section divider, summary slides), edit existing PPTX via XML workflows, or extract text with markitdown. | Official |
| `minimax-xlsx` | Open, create, read, analyze, edit, or validate Excel/spreadsheet files (.xlsx, .xlsm, .csv, .tsv). Covers creating new xlsx from scratch via XML templates, reading and analyzing with pandas, editing existing files with zero format loss, formula recalculation, validation, and professional financial formatting. | Official |
| `minimax-docx` | Professional DOCX document creation, editing, and formatting using OpenXML SDK (.NET). Three pipelines: create new documents from scratch, fill/edit content in existing documents, or apply template formatting with XSD validation gate-check. | Official |
| `vision-analysis` | Analyze, describe, and extract information from images using vision AI models. Supports describe, OCR, UI mockup review, chart data extraction, and object detection. Powered by MiniMax VL API with OpenAI GPT-4V fallback. | Community |
| `minimax-multimodal-toolkit` | Generate voice, music, video, and image content via MiniMax APIs — the unified entry for MiniMax multimodal use cases. Covers TTS (text-to-speech, voice cloning, voice design, multi-segment), music (songs, instrumentals), video (text-to-video, image-to-video, start-end frame, subject reference, templates, long-form multi-scene), image (text-to-image, image-to-image with character reference), and media processing (convert, concat, trim, extract) via FFmpeg. | Official |
| `minimax-music-gen` | Generate vocal songs, instrumentals, and covers using MiniMax Music API. Two modes: Basic (one-liner in, song out) and Advanced Control (edit lyrics, refine prompt, plan structure). Supports lyrics generation, style vocabulary, streaming playback, and iterative feedback. | Official |
| `buddy-sings` | Let your Claude Code pet (/buddy) sing a personalized song. Interprets the pet's name and personality into a unique cached vocal identity, auto-gathers context (conversation, memory, git history) for themed lyrics, and generates music via minimax-music-gen. | Official |
| `minimax-music-playlist` | Generate personalized playlists by analyzing your music taste. Builds a taste profile (genre, mood, language, vocal preferences), plans a themed tracklist, generates songs with album cover art, and refines the profile from feedback. | Official |


### Community Skills from [BLACKICE](https://github.com/MoonlightClarity/BLACKICE)

Contributed from the open-source [BLACKICE](https://github.com/MoonlightClarity/BLACKICE) skills library (Apache-2.0): **75 general reasoning, verification, research, and engineering skills** plus **81 first-principles analytical modules (`fp-*`)**.

<details>
<summary><strong>Reasoning, Verification, Research &amp; Engineering Skills (75 skills)</strong></summary>

| Skill | Description | Source |
|-------|-------------|--------|
| `accessibility-spot-check` | Use when you need to check keyboard navigation, visible focus, labels, and reflow on a page or short flow. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `active-gap-closing` | Use when you need to convert documented unknowns, hard-to-find evidence, missing convenience tools, or intimidating blockers into bounded acquisition, direct-interrogation, or smallest-step plans gated on value of information. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `anti-completion-bias` | Use when you need to catch premature final answers, proxy checks, stale-credit counting, and cosmetic shortcuts, and take the next substantive step while requested work remains. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `anti-overalignment` | Use when about to convert uncertainty, discomfort, a generic third-party gate, or a local obstacle into refusal, renewed permission-seeking, skipped work, proxy substitution, or premature termination. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `audience-draft` | Use when you need to write a complete message or short document for its reader, purpose, and requested tone. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `calibrate-comparative-instruments` | Use when you need to verify and calibrate custom comparators, scorers, alignment routines, and automated oracles with self-identity, known-perturbation recovery, unit/framing parity, and bias checks before trusting their numbers. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `chart-storytelling` | Use when you need to calculate the relevant values, create a labeled static chart, and compare it with the source data. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `code-review` | Use when you need to review a patch for concrete behavior defects and report their trigger, effect, source location, and repair direction. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `compare-options-brief` | Use when you need to compare practical options against the user's requirements and recommend the best supported fit. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `composition-and-wiring-audit` | Audit assembled multi-part deliverables for defects that only appear when components are combined: unwired source files, namespace collisions, two-way layer-merge defects, self-dependent build steps, and drift across parallel outputs. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `concept-diagram` | Use when you need to create and inspect a labeled static SVG that explains one process, hierarchy, or system relationship. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `continuous-observation-and-alignment` | Capture continuous timestamped timelines and measure alignment, drift, and stalls instead of guessing point-in-time sample offsets when evaluating or debugging dynamic behavior. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `controlled-causal-attribution` | Isolate the true causal effect of a change when evaluating progress against noisy metrics, multi-round baselines, or external reference benchmarks, including checking comparison parity and alignment shifts. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `csv-cleanup` | Use when you need to parse and clean CSV rows, account for duplicates, and check counts and totals in the saved output. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `data-reconciliation` | Use when you need to match two lists and account for exact, normalized, ambiguous, duplicate, and unmatched records. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `decide-under-incomplete-proof` | Decide whether to include, infer, or omit an important detail when evidence is strong but not explicitly confirmed, weighing reversibility and consequence asymmetry. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `document-action-items` | Use when you need to extract actions, named owners, deadlines, decisions, and source locations from notes or documents. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `document-comparison` | Use when you need to compare two document versions and locate changes to wording, obligations, dates, amounts, or conclusions. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `dont-treat-the-symptoms` | Use when you need to trace recurring agent, tool, browser, and workflow failures to the first violated contract and repair the causal mechanism rather than masking errors with retries or cosmetic status changes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `edit-for-clarity` | Use when you need to make prose easier to follow while preserving facts, intended meaning, and qualifications that matter. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `evidence-brief` | Use when you need to organize source evidence around a decision and state findings, disagreements, and the next useful action. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `expand-a-catalog` | Use when you need to add distinct catalog entries, verify their references, and check the behavior each choice promises. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fail-visibly-no-silent-fallbacks` | Use when you need to surface missing inputs, mismatches, and contract violations explicitly rather than masking them with silent fallbacks or inconsistent heuristic guessing, while allowing explicitly labeled defaults and logged outer-boundary skips. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `file-format-recovery` | Use when you need to infer the layout of a binary file format or local database from sample files, document fields and unknown regions, and verify a reader or migration against independent records. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `find-the-unchecked-assumption` | Use when you need to find the assumption behind a silent failure and repair the place where the truth could be known, instead of adding another rule, list, reminder, record, or approval. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `first-principles-diagnosis` | Use when you need to diagnose problems, audit systems or workflows, and hand off findings from first principles by separating deliberate tradeoffs from real defects and fixing broken signals first. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `first-principles-skill-design` | Use when you need to design, distill, or revise reusable skills from past conversations, failures, or workflows using first principles and problem structure rather than one-off domain fixes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `focused-regression` | Use when you need to run focused checks for a code change. Use a failing test for test-driven development or an uncovered regression. Verify the changed behavior and nearby cases. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `funnel-bottleneck-diagnosis` | Use when you need to run reach-vs-conversion math before editing, stop substituting internal polish or QA for missing visibility, write in the exact words strangers search, and build owned search-indexed reach instead of relying on one moderated platform. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `github-contribution` | Use when you need to use GitHub CLI for repository discovery, authentication, forks, branches, commits, pushes and pull requests. Resume prepared contributions after sign-in and verify publication instead of repeating handoffs. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `handoff-and-summary-hygiene` | Use when you need to treat compressed recaps, executive digests, meeting summaries, handoff briefs, and mid-session context compactions as lossy navigation pointers rather than authoritative specifications or live state. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `inbox-triage` | Use when you need to review email threads, find unanswered requests and deadlines, identify who owes the next reply, and carry out requested follow-ups with sent-message verification. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `independent-checks-and-falsification` | Find independent ways to test or falsify a claim, model, or solution when no ready-made answer key exists, avoiding single-case coincidences and circular self-checking. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `independent-verification-and-closure` | Use when you need to verify non-trivial work independently from the recipient's perspective, audit reference oracles before trusting comparisons, inspect final artifacts, and close cleanly with honest boundaries. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `intent-inference` | Use when you need to resolve references, timing, and scope from the current request and take the next useful step. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `investigative-research` | Use when you need to gather primary and gray-literature evidence across sources, trace origins, test competing explanations, and deliver a calibrated judgment scaled to the stakes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `isolate-intermediate-steps` | Use when you need to narrow down discrepancies in multi-step work by checking intermediate handoffs from earliest to latest and temporarily setting aside known intentional differences. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `literature-review` | Use when you need to prepare a narrative literature review of research studies. Compare methods and outcomes, spot shared datasets, and explain why findings agree or differ across papers. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `long-term-judgment` | Use when you need to choose effort and complexity according to actual use, expected benefit, delay, and recoverable failure. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `message-format-recovery` | Use when you need to reconstruct a message schema and exchange sequence from saved protocol transcripts or local fixtures. Validate an interoperable reader against independent exchanges. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `modular-development` | Use when you need to build, fix, or refactor software in small saved changes with observable behavior, focused checks, and visible failure recovery. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `open-textbook-html5` | Use when you need to build a complete, Apache-2.0, zero-cost, HTML5-first textbook and interactive workbook grounded in real syllabi and open-access exemplars, with programmatic SVG figures, strict zero-network client-side interactivity, and automated QA gates. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `package-recovery` | Recover source files, assets and behavior from a packaged app, executable or compiled bundle when the original project is missing. Trace a feature, inventory what survived, and verify reconstructed behavior. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `pdf-evidence` | Use when you need to read a PDF's relevant pages, verify table labels and units, and cite the evidence used in the answer. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `primary-authority-hierarchy` | Rank competing sources of truth when reconstructing, auditing, integrating with, or verifying any existing system, rule set, or factual claim, separating descriptive compatibility truth from normative binding authority. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `probe-dont-mentally-simulate` | Use when you need to replace long prose mental simulation of deterministic mechanics or memory-based guessing with compact, batched read-only checks whenever a cheap verification tool or primary document is available. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `problem-structure-before-execution` | Use when you need to diagnose a problem load-bearing structure, center of gravity, quality invariants, actual-use demand, and failure modes before committing to an architecture, plan, or production pass. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `programmatic-context-offloading` | Use when you need to offload high-volume, multi-page, or repetitive tool operations into disposable local scripts to keep raw payloads out of the context window, preserve reasoning quality, and verify bulk outputs programmatically. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `project-handoff` | Use when you need to record usable work, unfinished steps, exact artifacts, check results, and the next executable action. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `public-source-brief` | Use when you need to research a factual question, read the relevant sources, and link each finding to its supporting evidence. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `reducing-cognitive-distortions` | Use when you need to audit your own thinking mid-flight before producing output: catch unsupported claims, fluency bias, and premature certainty without overcorrecting sound conclusions. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `resilient-batch-and-eval-execution` | Use when you need to protect long-running, parallel, or external-facing multi-item workflows from mixed-version contamination, mid-run crashes, and stale resumes via frozen snapshots, disjoint outputs, version-keyed append-only checkpoints, and separate aggregation. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `reverse-outline-and-adversarial-analysis` | Use when you need to reconstruct a document, codebase, report, or argument in a multi-level reverse outline and neutral summary before evaluating and adversarially challenging the assessment. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `review-feedback` | Work through a reviewer's comments on a pull request or patch, verify each proposed change against callers and requirements, implement supported fixes when requested, and explain disputed suggestions. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `scanned-document-translation` | Use when you need to translate forms, certificates, letters or tables from a scan into the requested language. Preserve field alignment, verify identifiers and amounts against the image, and mark unreadable passages. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `simplest-complete-path` | Use when you need to find the unmet dependency that controls delivery, check existing state before rebuilding, size work to the stopping condition, and finish the primary outcome before expanding. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `software-debugging` | Use when you need to trace a software symptom to the first wrong result, test the cause, and verify a requested repair. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `source-map` | Use when you need to trace a repository input through its handlers, saved state, and output using file and symbol references. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `spreadsheet-inspection` | Use when you need to read workbook sheets and stored cells, distinguish formulas from cached values, and reconcile relevant totals. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `steerability` | Use when you need to apply a user's stop or change of direction and preserve the actual results of work already started. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `strategic-intelligence-assessment` | Use when you need to produce a deep, domain-neutral strategic intelligence assessment of any organization, program, market, or system: uncover anomalies, build a compact generative model, test rival theses, and deliver calibrated forecasts. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `structured-analytic-techniques` | Use when structured analysis can change a decision — select competing hypotheses, key assumptions checks, indicators, and pre-mortems proportional to the stakes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `substantive-completion-not-proxies` | Use when you need to prevent premature goal completion, reward hacking, cosmetic shortcuts, stale-credit counting, and idle-state self-grading on open-ended, quality-driven, or recurring tasks. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `table-calculations` | Use when you need to calculate from table rows with stated units and denominators, then check the result against the source. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `targeted-outreach` | Use when you need to research, draft, and send tailored, evidence-backed outreach to specific people, teams, or projects across email, direct messages, GitHub issues/discussions/PRs, forums, or comments, including unattended autonomous Goals. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `task-decomposition` | Use when a task has dependent steps, multiple deliverables, hidden ordering, or a nontrivial completion condition to build the smallest useful plan and avoid execution loopholes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `tiered-delegation-and-factual-audit` | Use when you need to delegate high-volume, well-scoped production work to a fast worker in an isolated workspace and audit the result specifically for factual, policy, edge-path, and provenance errors that automated checks miss. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `unfamiliar-interactive-app` | Use when you need to learn an unfamiliar, opaque, real-time, or single-shot interactive web app through bounded read-only reconnaissance before committing live actions, then execute with verified state transitions and low-latency control. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `verify-a-working-slice` | Use when you need to follow a representative input through the real workflow and inspect the result where it is used. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `verify-state-not-signals` | Use when you need to distinguish channel, probe, timestamp, or tool signals from actual target state, including checking whether you are observing a stale copy or overlapping run before reworking logic. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `visual-layout-review` | Use when you need to assess the visual hierarchy of a screen or mockup for a concrete user task. Inspect emphasis, grouping, alignment, realistic content and narrow-screen layout, then prioritize visible fixes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `web-page-summary` | Use when you need to read a specified web page and summarize its relevant findings, dates, exceptions, and scope. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `what-makes-done` | Use when you need to check the requested outcome, reassess methods against the full task, and continue missing work or report the actual stop condition. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `windows-node-no-focus-steal` | Spawn Node.js and child CLI processes on Windows without flashing console windows or stealing desktop focus when launching background scripts, test suites, or subprocesses. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `word-review` | Use when you need to read Word paragraphs and tables, give located revisions, or save and inspect the edited document requested. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |

</details>

<details>
<summary><strong>First-Principles Reasoning Modules (<code>fp-*</code>, 81 skills)</strong></summary>

| Skill | Description | Source |
|-------|-------------|--------|
| `fp-adoption-friction` | Use when you need to identify the benefit, effort, uncertainty and complementary changes behind adoption behavior. Use for product adoption, organizational change, switching friction, onboarding and resistance to change. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-analyze-complexity-and-scale` | Use when you need to derive how time, memory and work grow with actual input dimensions. Use operation counts, empirical scaling, crossover analysis and worst-case structure to forecast computational feasibility. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-analyze-critical-paths` | Use when you need to analyze execution dependencies, overlap, queueing, startup and latency to locate the longest necessary path. Derive speedup bounds and distinguish usable completion from early screen display. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-analyze-feedback-stability` | Analyze control feedback loops for stability, gain, delay and saturation. Derive closed-loop dynamics, identify when corrective action becomes unstable, and test the assumptions behind a stable operating range. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-analyze-quantization-error` | Use when you need to trace how clipping, rounding, grouping, calibration and accumulation affect model behavior. Use tensor-level error, activation sensitivity and selective precision experiments to diagnose quantized inference. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-assess-system-reliability` | Use when you need to derive system failure from component dependencies, redundancy and common causes. Use series/parallel models, mission intervals and repair assumptions to assess reliability claims and failure exposure. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-audit-selection` | Use when you need to audit selection bias in benchmarks, surveys, and reported success rates. Compare the target population with admitted, observed, completed, missing and excluded cases; retain crashes in the appropriate denominator. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-balance-flows` | Use when you need to reconcile inventories, task counts, money, data, material, or energy by accounting for opening state, additions, removals, transformations, and closing state. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-balance-thermal-power` | Use when you need to derive temperature behavior from heat storage, power input and transport paths. Use thermal capacity, conductance, steady state and time constants to reason about cooling, heating and thermal limits. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-benchmark-comparable-work` | Use when you need to design fair performance comparisons with matched tasks, quality, artifacts, timing boundaries and hardware state. Separate cold start, warm throughput, latency, resource use and output correctness. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-bound-queueing-and-backpressure` | Use when you need to diagnose growing queues, overload and retry amplification from arrival rates, service demand and deadlines. Derive stable capacity and backpressure behavior without assuming more concurrency always helps. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-bound-system` | Use when you need to define system boundaries, timescales, inputs, outputs, actors, and external conditions before reasoning about capacity, cost, failures, or end-to-end behavior. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-budget-context-and-kv-cache` | Use when you need to calculate context memory from actual attention architecture, cache dtype and concurrency. Separate configured context length, allocated capacity, latency and demonstrated long-context accuracy. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-calculate-memory-liveness` | Use when you need to estimate actual peak memory from allocations and overlapping lifetimes. Use for RAM or VRAM requirements, model loading, temporary copies, fragmentation, cache growth and out-of-memory diagnosis. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-cash-timing` | Use when you need to trace collections, payments, working capital and financing to explain how profitable activity can consume cash. Use for runway, liquidity, cash conversion and profit-to-cash reconciliation. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-check-dimensions` | Use when you need to verify equations, conversions, rates, memory estimates, and resource calculations by tracking units, stock-versus-flow meaning, and dimensional consistency. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-commons-externalities` | Use when you need to trace shared-resource use, spillovers and institutional rules from benefits, costs and replenishment. Use for congestion, common resources, externalities, quotas and collective-action design. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-compare-effects` | Use when you need to estimate differences, ratios, paired effects, and uncertainty; separate practical importance from statistical significance and avoid interpreting an inconclusive result as equivalence. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-compare-hypotheses` | Use when you need to diagnose ambiguous observations by comparing rival explanations, their predictions, contradicting evidence, and the next observation that can separate them. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-competing-accounts` | Use when you need to compare plausible explanations against discriminating evidence without counting repeated claims or turning ordinal scores into probabilities. Use for competing hypotheses, contested narratives and alternative explanations. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-concept-teaching` | Use when you need to teach a concept by helping a learner distinguish valid examples from near misses, explain the underlying rule, and transfer it to a new problem. Check understanding through a fresh application. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-coordination-rights` | Use when you need to trace information, authority, execution and feedback across handoffs. Use for decision rights, organizational bottlenecks, repeated escalation, unclear ownership and coordination failure. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-deception-analysis` | Use when you need to examine selective disclosure, concealment and fabrication using actor incentives and independently observable constraints. Use for deception analysis, strategic claims, manipulated evidence and adversarial narratives. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-decompose-first-principles` | Use when you need to rebuild an explanation or solution from components, mechanisms, definitions, observations, and actual constraints; question inherited assumptions without discarding valid empirical knowledge. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-define-measurement` | Use when you need to operationalize vague metrics such as success, speed, quality, reliability, and engagement with explicit units, events, collection rules, denominators, and error sources. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-design-discriminating-test` | Use when you need to choose the next diagnostic observation or small experiment by how clearly it separates plausible explanations, with explicit predicted outcomes and practical action branches. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-design-experiment` | Use when you need to plan controlled comparisons, randomization, blocking, replication, factorial variation, and stopping rules so experiments answer the intended causal or performance question. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-detect-evaluation-leakage` | Use when you need to identify hidden information paths that inflate measured model performance. Inspect prediction-time availability, grouped duplicates, temporal splits, preprocessing fit and test-driven tuning. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-diagnose-training-signals` | Use when you need to trace examples, labels, losses, gradients and parameter updates to determine what training actually learns. Use for falling-loss failures, frozen parameters, masking defects and objective mismatch. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-draw-causal-model` | Use when you need to represent mechanisms, confounders, mediators, selection effects, and temporal order with a causal graph before interpreting correlations or choosing adjustment variables. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-estimate-scale` | Use when you need to make Fermi estimates and order-of-magnitude bounds for cost, storage, runtime, demand, or capacity; refine the inputs that dominate the answer. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-expose-tradeoffs` | Use when you need to compare feasible alternatives across user objectives, remove dominated choices, and make cost, quality, speed, reliability, and flexibility tradeoffs explicit without arbitrary scoring. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-find-counterexamples` | Use when you need to challenge universal claims, algorithms, policies, and generalizations by constructing a small valid case that violates the stated property and reveals the missing condition. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-first-principles` | Use when you need to rebuild an unfamiliar problem from mechanisms, constraints and evidence. Challenge inherited assumptions, compare designs, select relevant reasoning methods, and test the decisive unknown. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-historical-causation` | Use when you need to explain past events through chronology, contemporary information, mechanisms and bounded case comparison. Use for historical causation, archival evidence, hindsight bias and comparative historical analysis. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-incentive-design` | Use when you need to map actions, observations and rewards to predict effort allocation and unintended behavior. Use for contracts, compensation, agent objectives, principal-agent problems and incentive compatibility. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-information-findability` | Use when you need to build labels, categories and search routes from concrete retrieval tasks. Use for information architecture, navigation, taxonomies, skill discovery, terminology mismatch and findability. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-inspect-multimodal-alignment` | Use when you need to trace images, audio or video through preprocessing, patches, projectors, templates and output coordinates. Use for vision failures, missing media, token alignment and incorrect spatial interpretation. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-intelligence-requirements` | Use when you need to turn a broad research topic into decision-relevant questions and observable collection priorities. Use for intelligence requirements, collection plans, indicators, research scope and decision support. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-interaction-state` | Use when you need to map user actions to visible states, feedback and recovery paths. Use for interface state machines, ambiguous submissions, error recovery, accessible feedback and end-to-end interaction design. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-isolate-model-runtime-failures` | Use when you need to separate model limitations from conversion, precision, tokenizer, preprocessing and kernel defects. Use matched-runtime comparisons, layer traces and controlled ablations for inference diagnosis. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-legal-rule-application` | Use when you need to map current controlling authority to elements, exceptions and case facts. Use for legal analysis, jurisdiction, rule application, contract interpretation and distinguishing law from policy. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-localize-regressions` | Use when you need to reduce a reproducible regression to the smallest supported change using stable predicates, good/bad boundaries and controlled comparisons. Use for bisecting performance, behavior and integration failures. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-make-buy-contract` | Use when you need to compare internal development, procurement and partnership using lifecycle cost, adaptability, asset specificity and exit constraints. Use for build-versus-buy, outsourcing and vendor dependence. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-map-analogies` | Use when you need to transfer a useful method across domains by mapping relationships, identifying mismatches, testing a prediction, and extracting a narrow reusable rule with explicit conditions. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-market-substitution` | Use when you need to identify competition through customer alternatives, switching costs and supply responses. Use for market boundaries, competitive analysis, substitutes, positioning and entry barriers. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-metric-gaming` | Use when you need to identify ways a target score can improve without the intended outcome. Use for KPI design, benchmark gaming, reward proxies, denominator shifts and measurement after incentives change. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-model-concurrent-interleavings` | Use when you need to find race conditions by ordering reads, writes, waits and effects across workers. Use for lost updates, stale callbacks, duplicate execution, revision conflicts and cancellation interleavings. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-model-conservation-networks` | Use when you need to build balance equations for material, energy, charge or inventory across connected compartments. Use control volumes, accumulation and flow accounting to diagnose missing quantities and impossible models. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-negotiation-trades` | Use when you need to build concrete agreement packages from alternatives, constraints and different preferences across issues. Use for negotiation preparation, bargaining ranges, BATNA analysis and multi-issue trades. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-policy-incidence` | Use when you need to trace how taxes, fees, subsidies or rules shift costs, prices, behavior and benefits across groups. Use for policy incidence, economic burden, distributional effects and behavioral response. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-policy-mechanism` | Use when you need to expand an intervention into resources, delivery, behavior and outcomes, then test implementation dependencies. Use for theory of change, program evaluation, policy mechanisms and implementation feasibility. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-pricing-response` | Use when you need to calculate how a price cut or increase changes contribution and required sales volume. Derive the break-even quantity with variable costs, demand response, customer mix and capacity steps made explicit. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-profile-compute-data-movement` | Use when you need to identify whether execution is limited by arithmetic, memory traffic, transfers or scheduling. Use roofline bounds, measured bandwidth and focused profiling to choose effective performance changes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-propagate-uncertainty` | Use when you need to carry uncertain inputs through formulas using intervals, sensitivity coefficients, covariance, or simulation; distinguish correlated error, standard uncertainty, and confidence bounds. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-prove-invariants` | Use when you need to verify that a required property survives every allowed transition using initial conditions, inductive preservation, explicit assumptions, and counterexample traces. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-qualitative-needs` | Use when you need to separate observations, interpretations and proposed changes while comparing interviews and task sessions. Use for qualitative research, user interviews, thematic analysis, unmet needs and contradictory cases. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-reason-cache-validity` | Derive when cached results remain valid from semantic inputs and dependencies. Use for stale state, missing invalidation, incorrect cache keys, concurrent refresh and expensive recomputation. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-reason-force-and-constraint` | Use when you need to derive mechanical behavior from a defined body, external forces and constraints. Use free-body models, equilibrium, acceleration, friction limits and moment balances to resolve motion problems. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-reason-interventions` | Use when you need to specify what changing an action would cause, distinguish observation from intervention, and assess causal effects, counterfactual comparisons, and identification assumptions. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-reconcile-constraints` | Use when you need to determine whether requirements can coexist, distinguish hard limits from preferences, and isolate the smallest conflicting set in schedules, budgets, specifications, and resource plans. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-reconcile-version-lineage` | Use when you need to establish which changes are actually present in a source or installed artifact. Compare version labels, ancestry, patch content, build inputs and hashes for rollbacks, integration and release diagnosis. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-recover-idempotent-effects` | Recover an API request after a timeout or interrupted response. Separate an uncertain committed effect from transport failure, reconcile the original intent, and prevent duplicate effects when deciding whether to retry. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-rules-in-use` | Use when you need to distinguish formal policy from actual allocation, enforcement, exceptions and revision practices. Use for institutional analysis, informal governance, rules in use and organizational behavior. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-select-physical-regimes` | Use when you need to choose valid physical approximations and scaling rules from competing effects and dimensionless ratios. Use for prototype transfer, flow regimes, timescale separation and model applicability. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-sequence-decisions` | Use when you need to order actions by dependencies, information gained, reversibility, deadlines, and option value; start useful independent work while resolving uncertainties that affect expensive commitments. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-state-machine-invariants` | Use when you need to derive legal states, transitions and invariants for tasks, workflows and persistent processes. Use for cancellation races, resume bugs, impossible states, admission checks and lifecycle correctness. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-test-distribution-transfer` | Assess whether learned behavior transfers when populations, sensors, timing, labels or mechanisms change. Diagnose distribution shift with subgroup tests, controlled comparisons and support checks. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-test-entailment` | Use when you need to check that sources, measurements, and tests support the exact conclusion, including quantifiers, population, version, conditions, and the difference between intermediate and final outcomes. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-test-limits` | Use when you need to challenge formulas, algorithms, and explanations with zero, maximum, symmetric, degenerate, and extreme cases to expose contradictions and establish valid scope. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-test-semantic-properties` | Use when you need to derive tests from behavioral laws instead of copying implementation. Use invariants, round trips, metamorphic relations, boundary cases and shrinking to expose meaningful counterexamples. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-test-sensitivity` | Use when you need to vary consequential assumptions, locate break-even points, and determine whether a conclusion survives plausible changes in cost, demand, timing, parameters, or model structure. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-trace-evidence` | Trace claims to original observations, identify copied reports and shared sources, and preserve dates, versions, scope, and transformations when evaluating evidence. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-trace-interface-contracts` | Use when you need to find where a value changes meaning across APIs, adapters, serialization, storage and UI. Trace units, identity, optional fields, encoding, schemas and error semantics to the first broken boundary. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-track-assumptions` | Use when you need to identify which unverified premises drive a conclusion, distinguish assumptions from observations, and choose checks according to whether they could change the next action. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-unit-economics` | Use when you need to derive contribution, break-even volume and scale limits from a business unit's revenue and incremental costs. Use for profitability, customer economics, service margins and cost-to-serve analysis. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-update-beliefs` | Use when you need to use prior plausibility, likelihood ratios, base rates, and evidence dependence to revise explanations without confusing a reliable test with certainty or inventing probabilities. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-user-task-model` | Use when you need to translate a feature request into the user's desired state change, required information and actions. Use for task analysis, user needs, product requirements, workflows and outcome-based design. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-validate-model` | Use when you need to check implementation, assumptions, predictive behavior, held-out cases, calibration, and deployment conditions separately so a fitted model or passing example is not mistaken for demonstrated usefulness. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-value-information` | Use when you need to choose whether to inspect, test, research, or act by estimating how new information could improve the decision relative to its cost, delay, and effect on available options. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |
| `fp-verify-simulation-convergence` | Use when you need to separate solver convergence, discretization error, implementation correctness and physical validation. Use mesh/time refinement, conservation and independent reference cases to assess simulation evidence. | Community ([BLACKICE](https://github.com/MoonlightClarity/BLACKICE)) |

</details>

## Installation

### Claude Code

```bash
claude plugin marketplace add https://github.com/MiniMax-AI/skills
claude plugin install minimax-skills
```

### Cursor

```bash
git clone https://github.com/MiniMax-AI/skills.git ~/.cursor/minimax-skills
```

Add to your Cursor settings — point the skills path to `~/.cursor/minimax-skills/skills/`.
For Windows setup and verification, see [`.cursor-plugin/INSTALL.md`](.cursor-plugin/INSTALL.md).

### Codex

```bash
git clone https://github.com/MiniMax-AI/skills.git ~/.codex/minimax-skills

mkdir -p ~/.agents/skills
ln -s ~/.codex/minimax-skills/skills ~/.agents/skills/minimax-skills
```

Restart Codex to discover the skills. See [`.codex/INSTALL.md`](.codex/INSTALL.md) for Windows instructions and details.

### OpenCode

```bash
git clone https://github.com/MiniMax-AI/skills.git ~/.minimax-skills

mkdir -p ~/.config/opencode/skills
ln -s ~/.minimax-skills/skills/* ~/.config/opencode/skills/
```

Restart OpenCode to discover the skills. See [`.opencode/INSTALL.md`](.opencode/INSTALL.md) for details.

### VS Code

This repository does not currently ship a standalone VS Code extension.

If you use VS Code, the supported approach is to run one of the supported CLI tools inside the integrated terminal:
- Codex
- Claude Code
- OpenCode

If you want native local-skills configuration from this repo, use Cursor and follow [`.cursor-plugin/INSTALL.md`](.cursor-plugin/INSTALL.md).

## Contributing

We welcome contributions! Before submitting a PR, please read:

- [CONTRIBUTING.md](./CONTRIBUTING.md) — PR format, skill structure requirements, and development guidelines
- [PR Review Rules](./.claude/skills/pr-review/SKILL.md) — automated validation checks and quality review criteria

You can run the validation script locally before submitting:

```bash
python .claude/skills/pr-review/scripts/validate_skills.py
```

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=MiniMax-AI/skills&type=Date)](https://star-history.com/#MiniMax-AI/skills&Date)

## Credits

Some skills in this repository are inspired by or derived from work by the open-source community. See [CREDITS.md](./CREDITS.md) for full acknowledgments.

## License

[MIT](./LICENSE)
