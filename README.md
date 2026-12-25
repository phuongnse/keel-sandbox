# Keel Sandbox

A small project on which a commit of [Keel](https://github.com/phuongnse/keel) proves itself with real agents before it is released. It may break at any time.

`scripts/sandbox.py` of Keel does all of it: it brings this repository back to the tag `start`, has it run the commit, and goes through the scenarios.

It needs the `keel-engine` GitHub App and the secrets `KEEL_APP_ID`, `KEEL_APP_PRIVATE_KEY` and `CLAUDE_CODE_OAUTH_TOKEN`. The rules of `main` must also require a review from Code Owners, since one scenario needs a change that waits for a person. The model is a cheap one, since this tries Keel and not the model.
