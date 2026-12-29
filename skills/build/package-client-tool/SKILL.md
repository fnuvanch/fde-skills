---
name: package-client-tool
description: Use when handing over code or a tool for someone else to run, as a repository, an installer or a zip. Makes it start from an empty folder with a README a non-author can follow.
---

# Package a client tool

Hand it over the way the client already works. In their repository, that is a branch and a pull request that pass their checks. Without one, it is a versioned package.

Aim for one command to start. Every extra step loses a reader.

**README, in order:** what it does in two sentences, how to run it as complete steps (get the files, open a terminal in the folder, type this), what is needed and whether it uses the internet, where to look first, how the code is laid out, how to run the tests, and known limits.

Describe the architecture as built. If a database is only a saved copy, say so. Don't say "change one file" about a move you haven't tried.

**Leave out:** virtual environments, dependency folders that can be rebuilt, caches, system files, generated databases, credentials, and mentions of files the reader won't get. Include licenses for borrowed code.

**Test it as a stranger:**

1. Clone or unzip into a new empty folder.
2. Follow only the README.
3. Run the tests.
4. Open each main page, and check for errors.
5. If documents are inside the package and were also sent separately, compare them.

Name the systems you tested on and the ones you didn't. Ask the person to open it once on their own computer. Record a checksum or version, so everyone can tell which copy is final.
