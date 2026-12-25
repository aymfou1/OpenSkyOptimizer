# Upload the tested 3.2.0 source archive

The source archive is prepared outside GitHub and is not yet committed to this repository.

1. Download `OpenSkyOptimizer-v3.2.0-source.zip` from the project maintainer's supplied package.
2. Open the repository's `source/` folder on GitHub.
3. Choose **Add file → Upload files**.
4. Upload the ZIP as `OpenSkyOptimizer-v3.2.0-source.zip`.
5. Commit the upload to `main`.
6. Open **Actions → Windows build and release → Run workflow**.
7. Confirm the Windows job passes tests, vet, and the build, then download its artifact.

The expected SHA-256 is:

`4e81314faa7edb93fa03ace3efcd598d00dfd65507cf0ceadc1be08e163ea7d8`

The Windows workflow expects this exact repository path:

`source/OpenSkyOptimizer-v3.2.0-source.zip`

To publish a formal GitHub Release, create a version tag such as `v3.2.0` after the source archive has been committed. The tag-triggered Windows workflow will build the executable, ZIP, and checksum and attach them to the release.

Do not upload API keys, local settings, user screenshots, private logs, or personal data.
