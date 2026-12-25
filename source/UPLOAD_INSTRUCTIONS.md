# OpenSky Optimizer 3.2.0 release process

The complete source archive is already stored in this repository as 12 ordered binary parts under `source/archive-parts/`. You do not need to upload the source archive manually.

## Automated Windows build

The GitHub Actions workflow:

1. Reassembles the source archive and checks its ZIP signature.
2. Extracts the source and verifies the required Go files.
3. Checks Go formatting.
4. Runs `go test ./...`.
5. Runs `go vet ./...`.
6. Builds the Windows x64 executable.
7. Packages the executable, Windows ZIP, matching source archive, GPL licence, and SHA-256 checksums.
8. Uploads a 30-day Actions artifact and publishes a GitHub prerelease.

The initial verified build is available from the [GitHub Actions run](https://github.com/aymfou1/OpenSkyOptimizer/actions). The first attempt to update an existing `v3.2.0` release was blocked by GitHub integration permissions, so the workflow now uses a fresh prerelease tag, `v3.2.0-verified.1`, to avoid modifying that existing release.

## Future versions

For a later version, update the version and source archive, then push a version tag such as `v3.3.0`. The same workflow builds and attaches the release assets.

Do not upload API keys, local settings, user screenshots, private logs, or personal data.
