# Contributing

Thanks for your interest in OpenSky Optimizer.

## Before submitting changes

- Keep the local listener bound to loopback unless there is a documented security design and explicit opt-in.
- Never log or persist provider API keys.
- Preserve native OpenAI-compatible tool calls and streaming behavior.
- Do not silently route requests to a paid model.
- Keep provider model IDs explicit and review free-tier terms before changing defaults.
- Keep request, image, and memory limits conservative for low-spec Windows PCs.

## Checks

With Go installed:

```sh
go test ./...
go test -race ./...
go vet ./...
```

For a Windows x64 build, use `build_windows.bat` from the source directory.

## Pull requests

Include a concise summary, the reason for the change, tests run, and any provider/API compatibility notes. Never include API keys, personal screenshots, or private logs.
