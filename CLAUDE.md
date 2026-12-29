# blood-transfuse

An opt-in GitHub Action that upgrades a Blood project to the newest compiler release and
opens one tested pull request. `upgrade.py` is the engine and also runs from a terminal.

## Rules for the code
- Python 3.10+, standard library only. No dependencies. Not written in Blood: Blood releases
  would break the tool that handles them.
- Tests: `python3 -m unittest discover -v`. They need no network, no Blood and no Clang: use a
  fake `blood` executable and local fixtures.
- Run commands as argument lists, never through a shell, always with a timeout.

## Rules for agents
- Never run, build, check or test other people's Blood projects on this machine, and don't
  install Blood or Clang on it. Real-project trials are done separately, in Docker.
- Don't open issues, PRs or comments on any repository but this one. Keep it private.

## What a run does
1. Read the `toolchain: "X.Y.Z"` pin from `workspace.blood` or `package.blood`. With no pin,
   the caller must pass `--from`. Find the latest stable release of `anomalyco/blood`. Stop
   successfully, changing nothing, if the project is already on it.
2. Download both compilers (`blood-X.Y.Z-linux-x86_64.tar.gz` or `-linux-arm64`) and check them
   against the release's `SHA256SUMS.txt`. Refuse on a mismatch. Refuse unsafe archive members.
3. Baseline with the old compiler: `blood check`, `blood test`.
4. With the new compiler, in this order: `blood pkg update`,
   `blood rewrite --to NEW --from OLD --apply --allow-dirty`, `blood lint --fix`.
5. `blood check` and `blood test` again. Sort failures into new, already failing and fixed.
   A timeout or a tool that could not run is "not judged", never a pass.
6. Write a patch, a JSON report and a PR body.

## Facts about Blood (0.0.26)
- Set `BLOOD_TOOLCHAIN=local` and `BLOOD_TOOLCHAIN_AUTO=0`, so the compiler that was started is
  the one that runs. Without it, a new compiler refuses pins below its minimum.
- `blood pkg update` goes before `blood rewrite`: stale lock refs make the rewrite fail.
- `blood rewrite --to` bumps the `toolchain:` pin itself, but holds it if a step was deferred or
  skipped. `--apply` needs a clean Git tree unless `--allow-dirty` is given.
- `blood rewrite` does not run on Windows. Blood needs Clang 16+ on Linux.
- Official guide: `docs/guide/upgrading.md` in `anomalyco/blood`.

## Security
- A project's code and tests are untrusted. Every `blood` command gets a minimal environment
  with no tokens and a separate HOME.
- The job that runs project code has a read-only token. A separate job, which never runs
  project code, receives only the patch and report and opens the PR.
- Treat the patch, the report and compiler output as untrusted in the publishing job: refuse
  paths outside the project, under `.git` or `.github`, and symlinks. Text put in a PR body
  must not break out of its code block or mention people.
- Never merge a PR. Never push to the default branch. Only push the bot's own branch.
