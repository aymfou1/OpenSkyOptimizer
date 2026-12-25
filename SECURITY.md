# Security Policy

## Supported version

The current project line is 3.2.x. Older builds may not receive fixes.

## Reporting a vulnerability

Please do not publish API keys, tokens, private screenshots, or exploitable details in a public issue. Contact the repository owner through the private vulnerability-reporting options shown on the GitHub repository profile, or open a minimal issue asking for a private contact route.

## Security expectations

- Bind the local bridge to `127.0.0.1` only.
- Keep provider credentials in process memory and out of logs/settings.
- Never commit secrets, private user data, or provider responses containing sensitive information.
- Do not disable Windows Defender or other security controls to run the application.
- Treat screenshots and prompts as sensitive data when forwarding them to cloud providers.
