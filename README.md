<p align="center">
  <img src="docs/assets/hero.svg" width="100%" alt="blood-transfuse. A new Blood version ships, your project gets a tested upgrade PR, you review it and you merge it.">
</p>

<p align="center">
  <a href="https://github.com/jramirez-codes/blood-transfuse/actions/workflows/ci.yml"><img src="https://github.com/jramirez-codes/blood-transfuse/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status"></a>
  <a href="https://blood-lang.org"><img src="https://img.shields.io/badge/written_in-Blood_0.0.26-dc1f3a?style=flat-square&labelColor=0a0a0a" alt="Written in Blood 0.0.26"></a>
  <img src="https://img.shields.io/badge/status-early_development-dc1f3a?style=flat-square&labelColor=0a0a0a" alt="Status: early development">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-dc1f3a?style=flat-square&labelColor=0a0a0a" alt="MIT license"></a>
</p>

**blood-transfuse** upgrades your [Blood](https://blood-lang.org) project when a new compiler version ships. It applies
the official migrations, tests the project before and after, and shows which failures are new.

> [!WARNING]
> **Not ready to use yet.** The command-line engine comes first, then the GitHub Action that opens the pull requests.

## How it works

<p align="center">
  <img src="docs/assets/steps.svg" width="100%" alt="Five steps: spot a new release, check and test your version, upgrade, compare the failures, open one pull request.">
</p>

1. **Spot.** Compares your `toolchain:` pin with the latest Blood release. If they match, it stops.
2. **Baseline.** Runs `blood check` and `blood test` on the version you use now.
3. **Upgrade.** Runs `blood pkg update`, `blood rewrite --to` and `blood lint --fix` with the new version.
4. **Compare.** Checks and tests again, then sorts failures into new, already there, fixed and not judged.
5. **PR.** Opens one pull request with the changes and what is left to do by hand. *Coming with the GitHub Action.*

It works on a copy, so your checkout is never changed. It never merges anything.

<img src="docs/assets/pulse.svg" width="100%" alt="">

An independent community project, not part of Blood. Written in Blood, much of it by AI agents.

## Develop

You need Docker. `dev/blood test` runs the tests with the pinned compiler.

## License

[MIT](LICENSE)

<sub>The artwork is original. Its lettering uses Anton and IBM Plex Mono (SIL Open Font License).</sub>
