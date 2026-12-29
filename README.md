<p align="center">
  <img src="docs/assets/hero.svg" width="100%" alt="blood-transfuse. A new Blood version ships, your project gets a tested upgrade PR, you review it and you merge it.">
</p>

**blood-transfuse** upgrades your [Blood](https://blood-lang.org) project when a new compiler version ships. It tests the
project on the old and the new version, applies the official migrations, and shows you which failures the upgrade caused and
which were already there.

> [!WARNING]
> **Early development.** The command-line engine comes first. The GitHub Action that opens the pull requests isn't ready yet.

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
