# Changelog

All notable project changes are documented here.

## [3.2.0] - 2026-12-25

- Removed NVIDIA provider integration.
- Added Groq Free Plan as a fixed backup route using `qwen/qwen3.8-27b`.
- Retained OpenRouter as primary using only `openrouter/free`.
- Locked provider model IDs so client-supplied or stale model names cannot select a different model.
- Added free-tier quota and preview-status warnings.
- Retained combined synthetic image + native function-call compatibility tests.
- Retained OpenAI-compatible tool-call and streaming pass-through.
- Retained loopback-only listener, request limits, image limits, and conservative local memory profile.
- Added OpenRouter-to-Groq fallback coverage.

## [3.1.0]

- Consolidated provider compatibility checks into a combined image-and-tool request.
- Added bounded retry handling for transient upstream gateway errors.
- Improved compatibility diagnostics.

## [3.0.0]

- Added multi-provider routing and failover.
- Added provider health and compatibility checks.
- Added request, image, and context safeguards.
