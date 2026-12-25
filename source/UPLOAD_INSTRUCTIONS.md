# Upload the GPL-licensed 3.2.0 source archive

The source archive is ready and includes the complete Go source, build script, tests, documentation, and GPL-3.0-or-later licence.

1. Download `OpenSkyOptimizer-v3.2.0-source.zip` from the maintainer's release package.
2. Open the repository's `source/` folder on GitHub.
3. Choose **Add file → Upload files**.
4. Upload the ZIP as `OpenSkyOptimizer-v3.2.0-source.zip`.
5. Commit the upload to `main`.
6. To publish, open **Releases → Draft a new release** and create/publish the version tag `v3.2.0` (only if this tag is not already used).

The tag starts the Windows release workflow. It checks formatting, runs tests and `go vet`, builds the Windows x64 executable, packages the GPL licence, and attaches these assets to the GitHub Release:
- `OpenSkyOptimizer.exe`
- `OpenSkyOptimizer-Windows-x64.zip`
- `OpenSkyOptimizer-v3.2.0-source.zip`
- `SHA256SUMS.txt`
- `LICENSE`

Expected SHA-256 for the source archive:

`095818ef8690b9a1be63badb0b3b555215c7ce64e9a2f4333ac8813695f37d36`

The expected repository path is:

`source/OpenSkyOptimizer-v3.2.0-source.zip`

Do not upload API keys, local settings, user screenshots, private logs, or personal data.
