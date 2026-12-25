# OpenSky Optimizer — Growth & Development Roadmap

**Product direction:** Open source, developed with professional product quality.  
**Current version:** 3.2.0 (working build; repository source publication is still pending).  
**Primary platform:** Windows 10/11 x64.  
**Design target:** modest Windows PCs, including systems with 8 GB RAM.  
**Core promise:** connect OpenSky to cloud vision and tool-capable models through a small, loopback-only OpenAI-compatible bridge.

This roadmap is a plan, not a claim that the listed future capabilities already exist. Dates are intentionally milestone-based rather than calendar promises.

---

## The two-track strategy

OpenSky Optimizer should be both:

1. **A real open-source project:** source available, reproducible builds, clear licensing, transparent issues, contribution guidelines, and no hidden paid routing.
2. **A polished Windows product:** straightforward setup, clear diagnostics, predictable performance, reliable updates, and documentation that a non-programmer can follow.

The open-source track builds trust and contributions. The product track makes the software usable by people who do not want to compile code or understand API plumbing.

## Current baseline — what is actually in place

### Already prepared

- Windows x64 standalone bridge, version 3.2.0.
- OpenAI-compatible local endpoint at `http://127.0.0.1:8765/v1`.
- Free-route configuration: OpenRouter `openrouter/free` as primary and Groq `qwen/qwen3.8-27b` as fallback.
- Combined synthetic image + native tool-call compatibility check.
- Bounded provider retry/failover behavior.
- Loopback-only listener, bounded request size and decoded image size, limited concurrency, screenshot conversion controls, and bounded conversation history.
- Provider keys held in process memory; local bridge key stored per-user.
- README, quick start, architecture, troubleshooting, changelog, security, contribution, issue, and PR documentation in this repository.

### Verified locally in the current working copy

The available 3.2.0 source was formatted and checked in this environment:

- `go test ./...` — passed.
- `go test -race ./...` — passed.
- `go vet ./...` — passed.
- Windows x64 cross-build — passed.

These are local build checks. They do not prove compatibility on every Windows computer or guarantee provider uptime.

### Still missing from the public repository

The GitHub repository currently contains documentation and project configuration, but **does not yet contain the complete application source tree or a published GitHub Release with the Windows executable and ZIP**. Those are the first release blockers. Do not promote this repository as a fully downloadable source release until they are uploaded and verified.

---

# Phase 0 — Make the public repository real

**Goal:** a visitor can inspect the code, reproduce the build, and download the same binary that was tested.

Tasks:
- [ ] Upload the complete 3.2.0 source tree: `main.go`, `main_test.go`, `go.mod`, build script, version notes, changelog, and build notes.
- [ ] Review the source before publishing: remove secrets, local paths, personal data, and machine-specific configuration.
- [ ] Run tests and Windows x64 build from a clean checkout of the GitHub repository.
- [ ] Compare the fresh build with the intended release package and publish SHA-256 hashes.
- [ ] Publish `v3.2.0` as a GitHub Release with the Windows ZIP and standalone EXE.
- [ ] Verify downloads from a separate browser session and test installation from the release assets.
- [ ] Add repository description and relevant topics in GitHub's About settings.
- [ ] Add a short demo GIF or screenshots showing the setup page, provider status, and OpenSky connection.

**Exit criteria:** source, build instructions, release assets, checksums, and README all refer to the same tested version. No secrets are present.

# Phase 1 — Reliability before features

**Goal:** make the bridge predictable when providers are slow, unavailable, rate-limited, or change their model catalogue.

Tasks:
- [ ] Build a provider compatibility matrix: vision input, function/tool calling, streaming, response format, and timeout behavior.
- [ ] Test image + tool calling in one request for every provider/model route.
- [ ] Distinguish authentication (401/403), quota (429), upstream failure (5xx), and local configuration errors.
- [ ] Add bounded timeouts, bounded retries, and cooldowns; do not retry indefinitely.
- [ ] Do not silently fall back to a paid model. Free-only routes must remain explicit and fixed.
- [ ] Preserve complete tool-call/result exchanges when context is trimmed.
- [ ] Add regression tests for duplicate requests and ambiguous outcomes.
- [ ] Provide a clear status page with last test time, selected model (when available), and reason a provider is unavailable.

**Exit criteria:** all critical provider tests pass; failed providers are marked unavailable rather than READY; no paid route can be selected accidentally.

# Phase 2 — Low-spec Windows performance

**Goal:** run comfortably on constrained computers without competing with OpenSky or the user's other applications.

Tasks:
- [ ] Measure idle RAM, peak RAM, CPU use, startup time, screenshot conversion time, and request overhead.
- [ ] Benchmark on at least three hardware profiles, including an 8 GB RAM / integrated-graphics PC.
- [ ] Keep one in-flight upstream request as the safe default; make concurrency changes evidence-based.
- [ ] Make screenshot sizing adaptive, with a visible preview of the resulting dimensions and estimated upload size.
- [ ] Avoid re-encoding images when the output would be larger or image quality would be needlessly reduced.
- [ ] Keep history trimming safe around tool calls and tool results.
- [ ] Add a safe mode with minimal logging and conservative limits.
- [ ] Test behavior when memory is low, the network disconnects, or the provider stalls.

**Proposed performance targets** (to be validated, not advertised until measured):
- Idle memory target: under 50 MB on a clean Windows 10 x64 test machine.
- Bridge-only CPU use: near zero while idle.
- No local language model required.
- No network listener exposed to the LAN by default.
- Clear error instead of unbounded memory growth when request limits are exceeded.

**Exit criteria:** publish repeatable benchmark methodology and real measurements. Do not claim “works on any PC” based on one laptop.

# Phase 3 — Professional Windows experience

**Goal:** make setup understandable without command-line knowledge.

Tasks:
- [ ] Replace the console-first experience with a small, accessible Windows interface or tray app.
- [ ] Add a first-run wizard with provider keys, free-tier warning, and a connection test.
- [ ] Clearly separate provider API keys from the local OpenSky bridge key.
- [ ] Add Start/Stop, Open OpenSky Settings, Copy Connection Details, and Test Providers actions.
- [ ] Add masked API-key entry and a safe “forget key” action.
- [ ] Provide redacted diagnostic export; never include secrets or screenshot payloads.
- [ ] Add a portable mode and a signed installer only after update/signing costs and distribution choices are understood.
- [ ] Add update checks that show release notes and require user approval before installing.
- [ ] Ensure voice behavior is clearly described as OpenSky's responsibility unless a separate audio feature is implemented.

**Exit criteria:** a new tester can install, configure one provider, connect OpenSky, and recover from a common error using the guide alone.

# Phase 4 — Engineering quality and maintainability

**Goal:** every future release is built and checked from the public source.

Tasks:
- [ ] Add GitHub Actions CI for pull requests and pushes: formatting, unit tests, race tests, vet, and Windows x64 build.
- [ ] Upload CI build artifacts for testing; publish release assets only from a tagged, reviewed release workflow.
- [ ] Add dependency update checks and secret-scanning safeguards.
- [ ] Add a security review checklist for URL handling, redirects, credentials, local listener exposure, image parsing, and request limits.
- [ ] Maintain a compatibility test suite with synthetic (non-personal) images and harmless test tools.
- [ ] Keep a release checklist with explicit PASS/FAIL evidence; no self-awarded 100/100 without a defined, reproducible scoring rubric.
- [ ] Keep backwards compatibility notes for config and API behavior.

**Exit criteria:** a clean GitHub checkout can be tested and built by CI, and the tagged release is traceable to the tested commit.

# Phase 5 — Open-source community

**Goal:** earn trust and attract useful contributors rather than chase vanity metrics.

Tasks:
- [ ] Enable GitHub Discussions for questions, ideas, and community support.
- [ ] Maintain issue templates and a clear Code of Conduct.
- [ ] Label approachable tasks as `good first issue` and `help wanted`.
- [ ] Publish a contributor guide with local build and test instructions.
- [ ] Create a public support policy: what is supported, expected response windows, and what information to include in bug reports.
- [ ] Publish a roadmap update and changelog with each release.
- [ ] Invite a small group of volunteer testers with different Windows hardware and provider accounts.
- [ ] Credit contributors and explain how decisions are made.

**Initial community targets** (goals, not forecasts):
- 10 independent testers who report reproducible results.
- 5 useful issues or improvement reports closed.
- 3 external contributions or documentation improvements.
- 25 verified installations before calling the product broadly validated.

# Phase 6 — Responsible discovery and growth

**Goal:** help the right people find the project after the download and support experience is ready.

Channels:
- GitHub topics and README search terms.
- A short YouTube demo showing setup, screenshot understanding, tool call, and provider failover.
- Relevant OpenSky, local-AI, Windows-optimization, and open-source communities where project posts are permitted.
- Helpful technical write-ups about low-memory cloud vision, safe provider failover, and compatibility testing.
- Release announcements with real changes, known limitations, checksums, and a direct download link.

Rules:
- Do not buy stars, followers, reviews, or downloads.
- Do not spam unrelated communities.
- Do not claim a model is free forever or a provider is always available.
- Do not publish user screenshots, prompts, logs, or credentials without explicit permission.
- Be transparent that provider terms, quotas, and model availability can change.

**Growth measures:**
- Successful installs, not just ZIP downloads.
- Percentage of users who complete the provider compatibility test.
- Number of reproducible bug reports resolved.
- Release-to-release upgrade success.
- Crash-free sessions and measured memory use.
- Returning contributors and support response quality.
- Stars and forks are secondary indicators, not the definition of success.

# Phase 7 — Sustainable product

Only after stability and real usage:
- [ ] Evaluate additional provider adapters using the same compatibility contract.
- [ ] Consider a provider-independent configuration format.
- [ ] Add optional advanced controls while keeping a safe beginner mode.
- [ ] Consider translations (starting with English, French, and Arabic) based on real community interest.
- [ ] Explore sponsorship or donations only with clear disclosure; the core build remains free and does not silently route to paid services.
- [ ] Publish a maintenance policy and end-of-support notice for old versions.

---

## Release gates

Every public release must pass all applicable gates:

1. **Source gate:** exact source and version are committed; no secrets or private data.
2. **Build gate:** clean checkout builds for Windows x64.
3. **Test gate:** unit, race, and static checks pass.
4. **Compatibility gate:** combined image + native tool-call test passes for every provider marked READY.
5. **Security gate:** credentials stay protected; listener stays loopback-only; request limits are enforced.
6. **Usability gate:** setup guide matches the UI and has been tested by another person.
7. **Distribution gate:** ZIP/EXE checksums match uploaded assets; installation and rollback instructions exist.
8. **Honesty gate:** known limitations and unverified claims are clearly disclosed.

A release is **not** called perfect because it scores 100. It is publishable only when each required gate has recorded evidence and there are no unresolved critical failures.

## Immediate next actions

1. Publish the 3.2.0 source tree to this repository.
2. Rebuild and test from a clean GitHub checkout.
3. Create the v3.2.0 GitHub Release and upload EXE + ZIP + SHA-256.
4. Add About description/topics and a product screenshot.
5. Recruit 5–10 volunteer Windows testers before broader promotion.

**North star:** make OpenSky Optimizer the small, trustworthy bridge that lets ordinary Windows computers use cloud vision and tool-capable AI through OpenSky—with transparent free-tier routing, measured performance, and a community that can inspect and improve the code.
