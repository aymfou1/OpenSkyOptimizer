# Troubleshooting

## OpenSky cannot connect

- Confirm OpenSky Optimizer is running.
- Confirm the base URL is exactly `http://127.0.0.1:8765/v1`.
- Use model alias `opensky-auto`.
- Use the local bridge API key shown by the companion, not an OpenRouter or Groq key.
- If startup reports that port 8765 is already in use, close the other process or application using that port.

## Provider reports 401 or 403

- Re-enter the provider key in the companion.
- Check that the key belongs to the selected provider.
- Check that the key has not been revoked.
- Do not paste API keys into issues, screenshots, or chat messages.

## Provider reports 429

The provider quota or rate limit may have been reached. Wait for its reset window. Avoid repeatedly running compatibility tests because they may count toward free-tier usage.

## Provider reports 502, 503, or 504

These errors generally indicate an upstream gateway, capacity, availability, or timeout problem. They do not by themselves prove that the local bridge is broken. The bridge may fail over to another provider if that provider is configured and has passed its combined compatibility test.

## Provider test fails image recognition or tool calling

A model may accept chat requests without supporting image input or native function calls in the exact API route being used. Only treat a provider as ready after the combined synthetic image-plus-tool test passes.

## The computer becomes very slow

- Close unused applications and browser tabs.
- Stop other local AI models and unload them from memory.
- Keep the optimizer's conservative screenshot and context settings.
- Ensure Windows virtual memory is enabled.
- Do not repeatedly relaunch the application if the whole computer is freezing; first restart Windows and investigate available disk space and memory.

## Privacy reminder

Prompts and screenshots are sent to cloud providers. Never include passwords, payment credentials, private documents, or information you do not want processed by the configured provider.
