# Publish OpenSky Optimizer 3.2.0

The complete source archive is already stored in this repository as 12 exact binary parts under `source/archive-parts/`. You do **not** need to upload the source ZIP manually.

## Publish the release

1. Open the repository's [Releases page](https://github.com/aymfou1/OpenSkyOptimizer/releases).
2. Click **Draft a new release**.
3. Create tag: `v3.2.0`.
4. Set the target to `main`.
5. Set the release title to `OpenSky Optimizer 3.2.0`.
6. Use this description:

   > First public Windows x64 release of OpenSky Optimizer. Includes the Windows executable, matching source archive, and GPL-3.0-or-later licence. This is an experimental release; feedback and reproducible bug reports are welcome.

7. Click **Publish release**.

## What happens automatically

Publishing the tag starts `.github/workflows/windows-release.yml`. The workflow:

- Reassembles the 12 source parts into the original ZIP.
- Verifies the exact SHA-256 before extracting anything.
- Checks Go formatting, runs tests and `go vet`.
- Builds the Windows x64 executable.
- Publishes the executable, Windows ZIP, source ZIP, checksums, and GPL licence as release assets.

Expected source archive SHA-256:

`095818ef8690b9a1be63badb0b3b555215c7ce64e9a2f4333ac8813695f37d36`

Do not create a duplicate tag if `v3.2.0` already exists. Check the [tags page](https://github.com/aymfou1/OpenSkyOptimizer/tags) first.

Do not upload API keys, local settings, user screenshots, private logs, or personal data.
