# OpenSky Optimizer

> **Release status:** The project overview, setup documentation, complete 3.2.0 source archive (stored as verified encoded parts), GPL licence, and Windows release workflow are published here. The Windows executable is built and attached automatically after the workflow passes all checks.

A lightweight Windows companion bridge for connecting OpenSky to cloud-based vision-language models through an OpenAI-compatible local API.

**Current package:** 3.2.0 · **Target:** Windows 10/11 x64 · **Default local endpoint:** `http://127.0.0.1:8765/v1`

> OpenSky Optimizer is an independent companion project. It is not affiliated with or endorsed by the OpenSky, OpenRouter, or Groq teams.

## What it does

OpenSky Optimizer runs a small local HTTP bridge. OpenSky sends requests to the bridge using an OpenAI-compatible API; the bridge forwards requests to configured cloud providers.

- **Free-tier provider routing:** OpenRouter's `openrouter/free` route first, with Groq's Free Plan model as a fallback.
- **Vision + tools compatibility checks:** a provider is considered ready only after a combined synthetic image and native function-call test succeeds.
- **Automatic failover:** eligible upstream errors can trigger fallback to the next provider.
- **Low local resource footprint:** no local language model is required; the bridge targets modest Windows PCs.
- **Screenshot controls:** image dimension, encoding, and request-size limits help reduce upload and memory pressure.
- **Conversation trimming:** bounds request history while preserving complete tool-call exchanges.
- **OpenAI-compatible responses:** native tool calls and streaming responses are passed through.
- **Local-only listener:** binds to loopback at `127.0.0.1`, not the local network.

## Providers in 3.2.0

| Priority | Provider | Fixed model route |
|---|---|---|
| Primary | OpenRouter | `openrouter/free` |
| Fallback | Groq Free Plan | `qwen/qwen3.8-27b` |

This version intentionally excludes NVIDIA. Provider model IDs are fixed by the application; client-supplied model names and stale settings are not allowed to switch the route to a paid model.

**Free-tier warning:** "Free" does not mean unlimited or guaranteed. Provider quotas, model eligibility, preview status, queue times, and availability can change. The bridge cannot inspect or enforce the billing status of an external provider account. Keep the account on its free plan and review the provider's current terms and usage dashboard.

## Download and install

1. Open the project's [GitHub Releases](https://github.com/aymfou1/OpenSkyOptimizer/releases) page.
2. Download the Windows x64 ZIP from the latest verified release.
3. Extract the ZIP to a folder you can find again.
4. Run `OpenSkyOptimizer.exe`.
5. Create API keys with the providers you intend to use:
   - OpenRouter: https://openrouter.ai/settings/keys
   - Groq: https://console.groq.com/keys
6. Enter the keys in the companion's local setup page, save, then run the provider compatibility tests.
7. In OpenSky, choose **Connect your own server** and enter:

   | Setting | Value |
   |---|---|
   | Base URL | `http://127.0.0.1:8765/v1` |
   | Model | `opensky-auto` |
   | API key | The local bridge key shown by the companion |

Keep the optimizer running while OpenSky is connected. Close MonstarX Studio and unload local models if you need to free RAM.

## Voice and microphone

OpenSky remains responsible for microphone capture, transcription, and any spoken-response feature. This bridge forwards text and screenshot payloads to cloud providers; it does not act as a speech-recognition or text-to-speech engine.

## Performance and safety defaults

The 3.2.0 package is configured with conservative limits intended for lower-spec Windows computers:

- Loopback listener: `127.0.0.1:8765`
- One in-flight upstream request
- 16 MiB maximum inbound request body
- 5-megapixel decoded-image limit
- 256 MiB Go soft heap limit
- Provider API keys held in process memory
- Local bridge key stored in the per-user settings file

These are application-level safeguards, not a guarantee against every crash, provider failure, or resource spike.

## Privacy

Requests may contain screenshots, conversation text, and tool definitions. The bridge forwards applicable request content to the selected cloud provider. Do not send passwords, payment details, private documents, or other sensitive information unless you have reviewed the provider's privacy and retention terms and are comfortable sharing that data.

Provider keys are held in process memory and are not written to the settings file. The local bridge key is saved in the per-user settings file. Stop the application or close its console to clear in-memory provider keys.

## Build from source

The source package uses Go and has no external Go module dependencies.

On Windows, from the extracted source directory:

```bat
build_windows.bat
```

To run checks in an environment with Go installed:

```sh
go test ./...
go test -race ./...
go vet ./...
```

See [ROADMAP.md](ROADMAP.md) for the development and growth plan, [CHANGELOG.md](CHANGELOG.md) for version history, and [docs/QUICKSTART.md](docs/QUICKSTART.md) for a compact installation checklist.

## Build and release automation

The complete 3.2.0 source archive is stored in `source/archive-parts/` as 12 ordered base64 chunks. The Windows Actions workflow concatenates and decodes those chunks, verifies the SHA-256 checksum, extracts the source, checks formatting, runs tests and `go vet`, builds the Windows x64 executable, and packages the release assets. The initial verified prerelease is triggered by the release marker in `source/PUBLISH_V3_2_0.txt`; later releases are triggered by version tags beginning with `v`.

[View GitHub Actions](https://github.com/aymfou1/OpenSkyOptimizer/actions) · [View releases](https://github.com/aymfou1/OpenSkyOptimizer/releases)

## Project progress

The roadmap, troubleshooting guide, community policies, issue templates, documentation checks, full source archive, and GPL-3.0-or-later licence are published. The Windows release workflow performs source integrity checks, formatting checks, tests, static analysis, and a Windows x64 build before attaching the executable and matching source to a GitHub Release. **The first public binary release remains experimental until the workflow completes successfully.**

[![Repository checks](https://github.com/aymfou1/OpenSkyOptimizer/actions/workflows/repo-checks.yml/badge.svg)](https://github.com/aymfou1/OpenSkyOptimizer/actions/workflows/repo-checks.yml)

## How to help

- Try the setup guide once a public binary release is available.
- Report reproducible problems using the [bug report template](https://github.com/aymfou1/OpenSkyOptimizer/issues/new?template=bug_report.md).
- Propose focused improvements using the [feature request template](https://github.com/aymfou1/OpenSkyOptimizer/issues/new?template=feature_request.md).
- Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before participating.
- Never post API keys, private screenshots, or sensitive prompts in public issues.

## Known limitations

- Cloud availability, free quotas, and model routing are controlled by the providers.
- A passing synthetic test proves only that the tested request worked at that moment; it does not guarantee successful desktop control for every request.
- The application has not been validated on every Windows device. Hardware-specific performance should be tested on the target PC.
- It is a companion bridge, not an official OpenSky plugin.

## License

OpenSky Optimizer is licensed under the **GNU General Public License v3.0 or later** (**GPL-3.0-or-later**). You may use, modify, and redistribute the software, including for a fee, provided you meet the GPL's conditions. When distributing object-code builds, distributors must also make the corresponding source available as required by the licence. Recipients retain the right to modify and redistribute the covered software under the same licence. See [LICENSE](LICENSE) for the full terms.

This licence does not automatically cover third-party services, trademarks, or separately licensed components.

## Project status

Version 3.2.0 is the current packaged version. It should be treated as an experimental companion until it has been tested on the target Windows PC with the user's own provider accounts.

## Suggested repository topics

`opensky` · `windows` · `go` · `openai-compatible-api` · `vision-language-model` · `openrouter` · `groq` · `cloud-inference` · `api-proxy`
