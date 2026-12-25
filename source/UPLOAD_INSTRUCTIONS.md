# OpenSky Optimizer 3.2.0 release process

The complete source archive is stored in this repository as 12 exact binary parts under `source/archive-parts/`. The Windows workflow reassembles it and verifies the expected SHA-256 before extracting or building.

## First verified public prerelease

The first public prerelease is published automatically by the Windows workflow after all of these steps pass:

- Reassemble and verify the source archive.
- Extract source and check required files.
- Check Go formatting.
- Run Go tests.
- Run `go vet`.
- Build the Windows x64 executable.
- Package the executable, source archive, licence, and checksums.

The release will be tagged `v3.2.0` and marked as an experimental prerelease. Its assets are the Windows executable, Windows ZIP, original source ZIP, SHA-256 checksum file, and GPL licence.

## Future versions

For a later version, update the version and source archive, then push a version tag such as `v3.3.0`. The same workflow builds and attaches the release assets for that tag.

Expected SHA-256 for the 3.2.0 source archive:

`095818ef8690b9a1be63badb0b3b555215c7ce64e9a2f4333ac8813695f37d36`

Do not upload API keys, local settings, user screenshots, private logs, or personal data.
