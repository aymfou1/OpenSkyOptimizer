# 3.2.0 source archive parts

The `part-01.bin` through `part-12.bin` files are the exact consecutive binary segments of `OpenSkyOptimizer-v3.2.0-source.zip`.

The Windows release workflow concatenates these files in filename order and verifies SHA-256:

`095818ef8690b9a1be63badb0b3b555215c7ce64e9a2f4333ac8813695f37d36`

Do not edit, re-encode, rename, or reorder these binary files. If the source archive changes, replace all parts and update the expected hash in `.github/workflows/windows-release.yml`.

The source archive is reassembled and SHA-256 verified by the Windows release workflow. Do not edit, reorder, or replace any part independently.
