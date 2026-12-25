# Architecture

## Request path

```text
OpenSky
  |
  | OpenAI-compatible HTTP request
  v
OpenSky Optimizer (127.0.0.1:8765)
  |
  +--> OpenRouter: openrouter/free
  |
  +--> Groq Free Plan: qwen/qwen3.8-27b
```

OpenSky connects to the local bridge. The bridge sends supported request content to the selected cloud provider. The local machine does not need to load a language model.

## Provider selection

- OpenRouter is attempted first.
- Groq is the configured backup.
- Provider readiness requires a combined synthetic image and native function-call test.
- Upstream failure handling is bounded; the bridge must not retry indefinitely.
- Fixed model routes are used to avoid a client-supplied model name selecting a paid model.

## Resource controls

The 3.2.0 configuration is designed for modest Windows PCs:

- Loopback-only HTTP listener.
- One in-flight upstream request.
- Bounded request body and decoded image size.
- Screenshot resize/compression controls.
- Bounded conversation history that preserves tool-call exchanges.
- Go soft memory limit.

These safeguards reduce avoidable local work but cannot guarantee the application will never encounter system memory pressure.

## Security boundaries

- Provider API keys are held in process memory.
- The local bridge key is stored in the per-user settings file.
- The listener binds to loopback, not all network interfaces.
- Request content can include screenshots and conversation data and is forwarded to cloud providers.
- The bridge cannot inspect or enforce a provider account's billing plan.

## Voice boundary

Microphone capture, speech recognition, and speech playback remain responsibilities of OpenSky or separate voice components. The bridge is an HTTP model-provider adapter, not an audio server.
