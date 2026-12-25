# Quick start (Windows)

## 1. Download and extract

Download the Windows x64 package from the GitHub Releases page when it is published. Extract the ZIP to a normal folder.

## 2. Add provider keys

Create keys from the provider dashboards:

- OpenRouter: https://openrouter.ai/settings/keys
- Groq: https://console.groq.com/keys

Keep both accounts on their free plans if you require zero-cost usage. Do not enable paid billing. Free quotas and eligible models can change.

## 3. Start the bridge

Run `OpenSkyOptimizer.exe`. The local configuration page should open in your browser. Add one or both provider keys and save. Run the combined provider compatibility tests.

A provider should be treated as ready only if the image-plus-tool test succeeds.

## 4. Connect OpenSky

Choose **Connect your own server**:

- Base URL: `http://127.0.0.1:8765/v1`
- Model: `opensky-auto`
- API key: the local bridge key shown by the optimizer

Leave the optimizer running while OpenSky uses it.

## 5. If it fails

1. Check that the optimizer console is still running.
2. Check the provider status in the setup page.
3. Do not repeatedly test a free provider; tests may count toward its quota.
4. Confirm the provider account remains on its free tier.
5. Copy the error message without sharing API keys.

## Voice

OpenSky handles microphone capture and transcription. The optimizer forwards text and screenshots; it does not supply speech recognition or text-to-speech.
