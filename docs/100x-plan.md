# `qu-ai-wei` Zero-Cost 100x Impact & Value Plan (Adversarial Review Draft)

> **Purpose:** A concrete, falsifiable plan to 100x the real-world impact, adoption, and defensible value of `LifelongLazyLearner/qu-ai-wei` (currently `v0.9.1`, 1,085 GitHub stars, 66 forks) with **$0 added recurring monetary cost**.
> **Review Mode:** Structured explicitly for adversarial review by Codex (see the review rubric in Section 7).

---

## 1. Hard Constraints (Non-Negotiable)

1. **$0 added monetary cost:** No paid hosting, no paid LLM API bills funded by the maintainer, no backend servers/databases, no paid SaaS or ads. Allowed free infrastructure only: GitHub Releases, GitHub Pages, GitHub Actions (public repo free tier), npm/PyPI public registries, static client-side JS, Python stdlib, and user-side/BYOK or copy-paste execution in free web chats.
2. **Preserve `npx skills add` purity (respect commit `a091ae6`):** Root skill installation must remain lean, deterministic, and passing `bash tests/validate.sh`. Do not reintroduce flat-build bloat or duplicate rule authorities (`CONTEXT.md` remains forbidden by `tests/skill_checks/package.py`).
3. **Single source of truth:** Never hand-maintain divergent copies of rules across web, CLI, and skill targets. All derived distributions must compile from canonical source files in CI.
4. **Ethical & editorial boundary intact:** Never position `qu-ai-wei` as an AI-detector bypass tool for evading academic/journal/employer policies. Preserve the arbitration order in `SKILL.md` (fact fidelity > user intent > authorial voice > natural Chinese > original form).
5. **Solo-maintainer time cap:** Every phase must be shippable in 1–2 focused weekends and deliver standalone 3–10x value even if later phases are cut.

---

## 2. Brutal Current-State Diagnosis (Grounded in Repo Evidence)

`qu-ai-wei` has unusually strong engineering discipline for a prompt-based skill (1,085 stars, 25 adversarial regression fixtures, evidence-graded `references/pattern-catalog.md`, randomized A/B blind review harness). Four structural bottlenecks cap its impact at ~1% of its potential:

1. **Credibility & Dogfooding Leak (High-leverage conversion blocker)**
   - In GitHub Issue #49 (*"感觉 README 就很AI味，本项目真的能够去AI味吗？"*), 8 separate visitors explicitly called out that `README.md` reads like textbook AI prose — at least one wrote *"所以没用它"*.
   - `README.md` line 10 uses the exact symmetric negation + triple-list cadence readers flag (*"不会替作者编观点、经历或细节，也不会把技术文档、公文和学术文字统一改成聊天口吻"*).
   - `README.md` lines 22–24 showcase a flagship "After" that still reads *"团队本季度围绕提质增效开展了系统化实践，发布 3 个版本，修复了 17 个线上问题"* — technically faithful to `SKILL.md`'s preservation rules, but visually weak as a first-impression demo because corporate buzzwords survive untouched.

2. **The "Single-Pass Defensive Stiffness" Quality Ceiling**
   - In `tests/zhuque-smoke.md` (cases 05–06), `qu-ai-wei` did not reduce the `疑似 AI, 100%` label vs. the unedited draft (though it beat the naive prompt's `AI, 100%`), and a human reader specifically noted: *"各版整体的句法过于完整、规整，读起来不像日常写作"*.
   - **Root cause:** `SKILL.md` + on-demand `references/` put heavy cognitive bookkeeping on the LLM in a single pass (~40KB of rules + silent mental fact ledger + argument graph + 8 pattern families + preservation constraints). Under heavy defensive constraint load, LLMs collapse toward safe, low-variance, over-complete "editorial average" Chinese.
   - **Information-theoretic ceiling:** On hollow AI drafts (uniform mid-level abstraction, zero concrete lived detail), pure "invent nothing + drop nothing" rewriting can only polish the shell; it cannot recover asymmetric human detail without either (a) author voice anchors or (b) targeted author-supplied detail slots.

3. **Distribution Trapped in a <1% Niche**
   - Today, the only documented install path is `npx skills add` for CLI coding agents (`codex`, `claude-code`, `kimi-code-cli`, `cursor`, `opencode`), and `homepageUrl` is empty.
   - 99% of Simplified Chinese writers who suffer from AI prose (WeChat/公众号 authors, Xiaohongshu/Zhihu writers, PMs, researchers, students, ops/marketing teams, DeepSeek/Kimi/Doubao/Yuanbao web users) will never install Node.js or run a terminal skill CLI.
   - Even for developers, usage is manual and sporadic (copy-paste into an agent session) rather than embedded in daily writing surfaces (PRs, Markdown docs, Obsidian, VS Code, browser).

4. **Pure-Prompt Commodity Trap (Low Moat, High Token Tax)**
   - A markdown-only skill is trivial to fork/copy, expensive in context tokens, non-deterministic in CI, and offers no objective diagnostic before invoking an LLM.
   - Meanwhile, the repo already owns an under-monetized/under-leveraged strategic asset: 25 adversarial fixtures (`tests/fixtures/`), deterministic contract checks (`tests/skill_checks/`), and a randomized blind-review harness (`tests/blind-review/prepare.py`). Almost nobody in the Chinese writing-AI ecosystem has turned that into an open benchmark or deterministic toolkit.

---

## 3. The 100x Multiplicative Value Model

"100x impact" is decomposed into four multiplicative levers rather than one speculative bet:

$$\text{Impact} = \underbrace{\text{Craft \& Conversion}}_{2.5\times} \times \underbrace{\text{Addressable Surface Area}}_{10\times} \times \underbrace{\text{Repeat Usage Frequency}}_{2.5\times} \times \underbrace{\text{Ecosystem / Benchmark Moat}}_{2\times} = \mathbf{125\times}$$

| Dimension | Baseline (Today) | 12-Month Target (Zero Cost) | How Measured ($0 Cost) |
|---|---|---|---|
| **Core craft & proof** | README mocked in #49; 05–06 still stiff; no public blind-eval stats | Human-authored README; >70% blind human preference vs. naive prompt on held-out Chinese drafts with 0% fact regression | `tests/blind-review/prepare.py` blind runs + Issue #49 closure |
| **Addressable users** | Terminal/coding-agent users only (`npx skills add`) | All Simplified Chinese writers via 0-install GitHub Pages X-Ray + 1-click Web Chat Prompt Compiler + multi-platform packs | GitHub Pages visits (Cloudflare Web Analytics free) + Release/npm/PyPI downloads |
| **Workflow frequency** | Occasional manual chat paste | Always-on Markdown/PR lint via CLI & GitHub Action + editor/Obsidian integration | GitHub Action adopters + CLI downloads + active forks/stars |
| **Ecosystem authority** | 1,085 stars; one skill among many | Reference Simplified Chinese Rewrite Benchmark (`qu-ai-wei-bench`) + deterministic prose linter standard | External citations, community model-eval PRs, stars/clones growth |

---

## 4. Phased Execution Plan (Zero Cost, Gated)

### Phase 0 — Stop the Bleeding: Dogfooding & Front-Door Conversion (Weekend 1)
**Goal:** Eliminate the credibility leak exposed by Issue #49 before amplifying distribution.

- **0.1 Human-rewritten `README.md` (and synced `readmes/README.*.md`):**
  - Rewrite `README.md` in crisp, plain, asymmetric human Chinese — explicitly eliminating symmetric negation pairs, corporate filler, and repetitive section cadence.
  - Replace the weak #1 hero demo (`围绕提质增效开展了系统化实践`) with **3 high-contrast, realistic before/after examples** (1) a bloated product/tech postmortem, (2) a stiff creator essay / 公众号 intro, (3) a protected technical/human case showing restraint — plus a side-by-side structural diff explaining *why* each cut worked.
  - Reply publicly in Issue #49 linking the commit diff and inviting commenters to critique the rewrite. Turning a viral criticism thread into public dogfooding proof is a massive trust multiplier.
- **0.2 Zero-CLI "30-Second Web Chat Copy" path in `README.md`:**
  - Add a compact, ready-to-paste prompt block (auto-validated in CI against a strict char budget, e.g. ≤1,200 chars) for users on DeepSeek / Kimi / Doubao / ChatGPT / Claude web who do not use coding CLIs.
- **Gate / Kill Criterion:** 5 independent Chinese readers rate the new README's own prose ≥4/5 for naturalness (no "AI-flavor" callouts) and prefer the hero before/after demos over the current ones.

---

### Phase 1 — Break the Quality Ceiling: Hybrid Deterministic + LLM Architecture (Weeks 2–3)
**Goal:** Make `qu-ai-wei` measurably better than any raw prompt — simultaneously **higher fidelity** AND **more natural/less stiff** — while cutting prompt token bloat by 50%+.

- **1.1 Optional Zero-Dependency Python Engine (`scripts/qu_ai_wei_lint.py` + `scripts/verify_ledger.py`, Python stdlib only):**
  - Progressively enhanced: `SKILL.md` remains 100% functional without shell/Python (critical for restricted runtimes noted in `tests/zhuque-smoke.md`), but agents with shell tools run a fast 3-step loop:
    1. **Pre-pass (`diagnose`):** Deterministically extracts a **Fact & Protected-Span Ledger** (numbers, dates, units, percentages, quoted spans, inline code, citations `[1]`, placeholders `XX/[姓名]`, credential red-flags) AND computes **high-precision structural diagnostics** (symmetry skeleton density, repeated discourse-marker chains, paragraph-length uniformity, sentence-length CV / burstiness, consecutive weak-verb nominalizations). Outputs compact JSON.
    2. **Targeted Rewrite (LLM):** Because deterministic code owns bookkeeping and credential/placeholder detection, the LLM stops burning attention on 30KB of defensive tables and loads only the triggered pattern subsets — focusing its capacity on natural Chinese topic-comment flow, rhythm variation, and discourse restructuring.
    3. **Post-pass (`verify`):** Deterministically diffs the draft against the extracted Fact Ledger: catches dropped/altered numbers, mutated protected quotes, detached citations, leaked credentials, surviving forbidden symmetry shells, and flat sentence-length variance *before* delivering the final text.
- **1.2 Break the Information-Theoretic Ceiling with Two Opt-In Modes:**
  - **Voice Anchor (`--voice` / paste 1–2 paragraphs of the author's own writing):** Extracts concrete cadence cues (sentence length distribution, punctuation habits, pronoun/ellipsis style, formality) so output converges on *the author's* voice instead of generic "LLM neutral editor voice".
  - **Hollow-Slot Interview Mode (opt-in for heavily AI-generated drafts):** Instead of keeping hollow abstractions (`开展了系统化实践`) or hallucinating specifics, flags up to 3 high-impact hollow spans and asks the author 1-line factual prompts (e.g., *"具体改了哪一步流程？"*), then weaves the user's raw answers into natural prose.
- **1.3 Tightened Rhythm Craft in `SKILL.md`:**
  - Directly operationalize the finding from `tests/zhuque-smoke.md` line 179 (allowing natural Chinese subject/connector omission and asymmetric sentence cadence where context is clear, without collapsing into fake colloquialism).
- **Gate / Kill Criterion:**
  - Precision/recall gate on `diagnose`: **<10% false-positive flag rate** on a held-out human-authored Chinese control set (news, essays, tech docs, classical/modern public-domain prose) and **100% recall** on credential/placeholder/protected-quote regressions across `tests/eval-manifest.txt` cases 01–25.
  - Blind A/B gate (`tests/blind-review/prepare.py`): Hybrid v1.0 must beat v0.9.1 and the naive prompt on blind human naturalness with **zero** fidelity regression on held-out drafts (including fresh 400+ char creator drafts comparable to Zhuque 05–06). If Voice Anchor or Hollow-Slot Interview adds complexity without measurable blind-review win, cut it.

---

### Phase 2 — 10x Distribution Without a Backend: Static GitHub Pages "AI味 X-Ray & Precision Prompt Compiler" (Weeks 4–5)
**Goal:** Reach the 99% of Simplified Chinese writers who will never run `npx skills add`, at **$0 hosting and $0 inference cost**, with **100% client-side privacy**.

- **2.1 Static Web App on GitHub Pages (`homepageUrl` set on repo):**
  - Built in a clean `site/` (or dedicated `gh-pages` build artifact, excluded from `npx skills` discovery) running a JS port of the exact Phase 1 deterministic diagnostic rules (compiled from one shared JSON/YAML rule spec in CI so Python and JS never drift).
  - **Core 3-step zero-login, zero-API-key UX:**
    1. **Paste text → Instant Client-Side X-Ray (0ms network, text never leaves browser):** Inline color-coded highlights for structural symptoms (对称骨架, 假揭示, 抽象名词堆叠, 句长过于均匀, 占位符/凭证告警) + Rhythm Telemetry bar (sentence-length variance, repetition ratio, dense-connector streaks). Explicitly framed as *"编辑诊断线索，非 AI 身份鉴定"*.
    2. **One-Click "Copy Precision Prompt" (Works with free DeepSeek / Kimi / Doubao / Yuanbao / ChatGPT / Claude):** Compiles a **surgical, minimal prompt** embedding *only* the user's text + the exact extracted Fact Ledger + the 2–4 rules actually triggered (typically 60–80% shorter than pasting `SKILL.md`), plus optional tone selector (公众号/技术文档/学术/公文/小红书) and optional 1-paragraph Voice Anchor.
    3. **Paste-Back Verifier Tab:** User pastes the LLM's rewrite back → instant browser diff + deterministic Fact Ledger verification (green/red check on every number, quote, citation, and rhythm improvement!).
  - **Optional Power-User Tab:** Direct client-side BYOK (OpenAI-compatible / DeepSeek / OpenRouter endpoint called directly from the user's browser — zero proxy, zero maintainer cost) + one-click `npx skills add` copy button for coding-agent users.
- **2.2 Shareable Before/After Diagnostic Card (Organic Virality Loop):**
  - Client-side Canvas/SVG export of a clean "AI味诊断前后对比卡" (showing structural symptoms removed, rhythm variance improved, 100% facts preserved — with user-opt-in text or redacted metrics) tailored for Zhihu / Xiaohongshu / WeChat / X sharing, watermarked softly with the GitHub Pages URL.
- **Gate / Kill Criterion:**
  - Must achieve <100KB gzipped bundle, zero external tracker dependencies, 100% parity with Python rule tests in CI.
  - Within 30 days of launch post (Zhihu / V2EX / Linux.do / Xiaohongshu / X), track whether non-CLI users actually complete the Paste → Copy Prompt → Verify loop. If <20% of visitors interact past paste, simplify UX before building any further web features.

---

### Phase 3 — 3x Frequency & Developer Lock-In: Deterministic CLI, Pre-Commit & GitHub Action (Weeks 6–7)
**Goal:** Turn `qu-ai-wei` from an occasional manual chat skill into automated writing infrastructure for Chinese engineering teams, indie blogs, and open-source docs.

- **3.1 Zero-Dependency CLI (`qu-ai-wei-lint`, published to PyPI and/or npm via GitHub Actions trusted publishing — $0):**
  - `qu-ai-wei-lint README.md docs/` → fast deterministic scan of Chinese Markdown files (ignoring code fences, YAML frontmatter, inline code, URLs, and quoted spans).
  - Flags: (a) leaked placeholders (`待补充`, `[姓名]`, `XX`), (b) credential patterns, (c) high-density AI structural templates (configurable strictness by doc type: `tech`, `blog`, `release-notes`, `strict`).
  - Supports `--format sarif` / `--format github` for native PR inline annotations and `--emit-prompt` to generate a surgical fix prompt for Codex/Claude Code.
- **3.2 Official GitHub Action (`LifelongLazyLearner/qu-ai-wei@v1` or `action.yml`) + `pre-commit` Hook:**
  - Runs on PR diffs (`*.md`) in <2 seconds, zero LLM API keys required, posts non-blocking advisory annotations on Chinese docs/blog posts/changelogs.
  - Every repo that installs the Action becomes a permanent organic billboard for `qu-ai-wei`.
- **3.3 Lightweight Native Integrations (Compiled from Single Source of Truth in Release CI):**
  - Auto-attach ready-to-use packs to GitHub Releases: Cursor/Windsurf rule files, Obsidian Copilot / Templater snippet, Raycast quick-action script, and optional local MCP server wrapping `diagnose` + `verify` tools.
- **Gate / Kill Criterion:**
  - Dogfood the GitHub Action on `qu-ai-wei` itself first (`README.md`, `docs/`, `readmes/`). Must run in <3s with 0 false-positive failures on human-edited docs before advertising to external repos.

---

### Phase 4 — Category Ownership & Compounding Moat: `qu-ai-wei-bench` (Weeks 8–10)
**Goal:** Turn the repo's hardest existing asset (`tests/fixtures/01`–`25` + `tests/blind-review/prepare.py`) into the **de facto open benchmark for Simplified Chinese prose rewriting & humanization**.

- **4.1 Public, Reproducible Benchmark Suite (`bench/` or companion repo `qu-ai-wei-bench`):**
  - Expand the 25 fixtures to **50 curated, license-clean Simplified Chinese tasks** across 6 real genres (tech postmortem, academic/engineering abstract, WeChat/Zhihu essay, product/brand copy, customer service/notice, protected human narrative) + 10 pure human control texts (testing restraint / false-edit rate).
  - Publish a **3-axis transparent scorecard** (no fake single magic number):
    1. **Fidelity & Restraint (Deterministic + Rubric):** Fact retention, protected quote exactness, citation binding, non-invention, credential/stop-gate compliance.
    2. **Structural Naturalness (Randomized Blind Human Preference):** Win/tie/loss rate via `tests/blind-review/prepare.py` protocol.
    3. **Rhythm & Symptom Telemetry (Deterministic):** Symmetry-shell elimination rate, sentence-length CV shift toward human reference band, lexical repetition reduction.
- **4.2 Static Leaderboard on GitHub Pages + Community PR Submissions:**
  - Publish initial comparative results across major models Chinese writers actually use (e.g., DeepSeek, Qwen, Kimi, Doubao, Claude, GPT, Gemini) under two conditions: *Naive Prompt* vs. *`qu-ai-wei` Hybrid* — using existing personal subscriptions / free tiers + reproducible scripts so the community and model labs can submit new runs via PR!
  - **Why this is a 10x compounding moat:** Model teams, Chinese AI bloggers, and researchers love citing concrete Chinese writing benchmarks. Every new flagship model release (DeepSeek-R2, Qwen-next, GPT-next, Claude-next) triggers a fresh wave of organic benchmark runs, PRs, articles, and backlinks to `qu-ai-wei` — permanently, at $0 cost.
- **Gate / Kill Criterion:**
  - At least 15 blind-evaluated tasks across ≥3 models with reproducible manifests and published failure cases (intellectual honesty beats hype). If community PR friction is too high, keep submission format to a single `outputs/*.md` tarball + automated deterministic verifier in GitHub Actions.

---

## 5. Architecture Boundary Plan (Protecting `npx skills add` Purity)

To avoid repeating the pre-`a091ae6` bloat while enabling all 4 phases:

| Layer | Location | Included in `npx skills add`? | Source of Truth? |
|---|---|---|---|
| Core Skill | `SKILL.md`, `references/*.md`, `agents/openai.yaml` | Yes (lean, token-budgeted in CI) | Yes (editorial policy) |
| Shared Diagnostic Rule Spec | `rules/signals.json` (tiny, schema-validated) | Yes (tiny, <15KB) | Yes (deterministic signals) |
| Optional Local Scripts | `scripts/diagnose.py`, `scripts/verify.py` (stdlib only) | Yes (optional progressive enhancement) | Compiles/reads `rules/signals.json` |
| Regression & Blind Review | `tests/` | No (dev/CI only) | Yes (behavioral contracts) |
| Static Web X-Ray + Leaderboard | `site/` → deployed to `gh-pages` via GitHub Actions | No | Imports `rules/signals.json` at build time |
| Multi-Platform Prompt Packs | Generated in CI → GitHub Release assets | No (never committed to `main`) | Compiled from `SKILL.md` + `rules/signals.json` |

*Note for Codex review:* Verify whether `npx skills@1.5.13 add . --list` and `tests/skill_checks/package.py` remain strictly clean with `rules/` and `scripts/`, or whether `site/` and `bench/` should live in a companion repository vs. subdirectories.

---

## 6. Pre-Mortem: Top 6 Ways This Plan Could Fail

1. **Over-engineering / Solo-Maintainer Burnout:** Trying to build Phases 0–4 simultaneously results in 5 half-baked pieces. *Mitigation:* Strict sequential gating; Phase 0 + Phase 1 alone justify `v1.0.0`.
2. **Deterministic Linter False Positives Destroy Brand Trust:** If the browser X-Ray or GitHub Action flags good human Chinese as "AI味", readers will roast it harder than Issue #49. *Mitigation:* Hard <10% false-positive gate on human control texts; frame strictly as structural editing clues, never an AI score; ship only high-precision rules first (credentials, placeholders, explicit symmetry shells, discourse-marker chains, statistical uniformity).
3. **Rule Drift Between `SKILL.md`, Python Scripts, and Web JS:** Updating a pattern in one place while forgetting another. *Mitigation:* Single `rules/signals.json` schema consumed by both Python and JS, enforced by cross-runtime parity tests in `validate.yml`.
4. **Two-Stage Hybrid Still Fails to Fix Stiffness:** If removing bookkeeping from the LLM still leaves generic prose, Phase 1 doesn't deliver a real quality leap. *Mitigation:* Blind A/B test on fresh 400+ char drafts before Phase 2; test Voice Anchor and Hollow-Slot Interview directly as controlled ablations.
5. **Web X-Ray → Copy-Paste Flow Has Too Much Friction:** Users might want 1-click rewrite without copying into DeepSeek/Kimi. *Mitigation:* Measure funnel drop-off; support one-click deep links / pre-filled prompt URLs where platforms allow + clean BYOK option without ever taking on maintainer API cost.
6. **Ethical Drift Into "Detector Bypass":** Users in comments (like Issue #49's Zhuque screenshot) want a "0% AI detector guarantee." *Mitigation:* Keep explicit refusal of policy evasion; educate users why structural craft + genuine author detail is the only sustainable fix.

---

## 7. Adversarial Review Prompt (Send This + Plan to Codex)

Copy and send the following prompt along with this plan (and point Codex at the `qu-ai-wei` repo):

```text
You are an adversarial principal engineer, product strategist, and skeptical open-source maintainer reviewing this "Zero-Cost 100x Plan" for `LifelongLazyLearner/qu-ai-wei`.

Inspect the actual repository first (`SKILL.md`, `README.md`, `references/`, `tests/`, `tests/skill_checks/package.py`, `tests/zhuque-smoke.md`, `tests/zhuque-pilot.md`, git history around `a091ae6` and recent PRs #52-#62) before commenting.

Do NOT be polite or generic. Attack this plan ruthlessly across these 7 dimensions:

1. **False Multipliers:** Which parts of the "100x" equation are wishful thinking? Where is the actual 10x leverage hiding that this plan missed or underweighted?
2. **Repository & Packaging Conflicts:** Check `tests/skill_checks/package.py`, `tests/validate.sh`, and the `npx skills add` install boundary (commit `a091ae6`). What breaks if we add `rules/`, `scripts/`, `site/`, or `action.yml` to this repo vs. splitting into a companion repo?
3. **The Deterministic Linter Trap:** Given Chinese syntax ambiguity and `SKILL.md`'s anti-blacklist philosophy, which specific deterministic signals in Phase 1/2 are genuinely high-precision vs. guaranteed false-positive factories? Name concrete Chinese counterexamples that would break each signal.
4. **The Quality Ceiling (`zhuque-smoke.md` 05-06 & Issue #49):** Does the proposed Hybrid (`diagnose -> rewrite -> verify`) + Voice Anchor + Hollow-Slot Interview actually solve the "overly complete, tidy syntax" problem, or does adding `verify.py` make outputs *even stiffer* by penalizing natural restructuring?
5. **Solo-Maintainer Scope Knife:** Assume the maintainer has at most 6 hours/week and $0 budget. Cut 50% of this plan without losing 80% of the impact. Tell me explicitly what to KILL, what to KEEP, and what to REORDER.
6. **Distribution Reality Check:** For Simplified Chinese writers (WeChat, Xiaohongshu, Zhihu, tech docs), is a GitHub Pages "X-Ray + Copy Prompt" site actually the highest-leverage $0 channel, or is there a higher-conversion zero-cost surface we missed (e.g., Chrome/Edge extension, Obsidian plugin, WeChat/Xiaohongshu native distribution, MCP registry, etc.)?
7. **Revised Verdict & Concrete Top-3 Next PRs:** End with a prioritized verdict (Go / Revise / Kill per phase) and the exact 3 highest-ROI PRs to execute first, with concrete acceptance tests for each.
```
