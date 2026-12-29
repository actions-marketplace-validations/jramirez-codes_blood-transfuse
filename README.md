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
2. **Baseline.** Runs `blood pkg fetch`, `blood check` and `blood test` on the version you use now.
3. **Upgrade.** Runs `blood pkg update`, `blood pkg fetch`, `blood rewrite --to` and `blood lint --fix` with the new version.
   Between the rewrite and the lint fixes, it adds the dependency entries that the new compiler finds missing to
   `package.blood`.
4. **Compare.** Checks and tests again, then sorts failures into new, already there, fixed and not judged. If the old
   version could not load the packages, nothing can be compared: failures are not judged, and the results say why.
5. **PR.** Opens one pull request with the changes and what is left to do by hand. *Coming with the GitHub Action.*

It works on a copy, so your checkout is never changed. It never merges anything.

<img src="docs/assets/pulse.svg" width="100%" alt="">

An independent community project, not part of Blood. Written in Blood, much of it by AI agents.

## Run it

You need Linux on x86_64 or arm64, `git`, `curl` and Clang 16 or newer. In a Git checkout without uncommitted changes:

```sh
blood-transfuse [PROJECT_DIR] [--from X.Y.Z] [--to X.Y.Z] [--out DIR] [--timeout SECONDS] [--toolchains DIR] [--no-add-deps]
```

It upgrades a temporary copy of the committed project and never changes your checkout. It writes three files to `--out`
(default `.blood-transfuse`):

- `changes.patch`: apply it with `git apply` from the root of the repository. It is empty when nothing had to change, and
  `git apply` refuses an empty patch.
- `report.json`: every command (except the extra runs that add missing dependency entries), and which failures are new,
  already there, fixed or not judged.
- `pr_body.md`: the same for people, as a pull request text.

| Option | Default |
|---|---|
| `PROJECT_DIR` | the current folder; it can be a subfolder of the repository |
| `--from` | the `toolchain:` pin in `workspace.blood` or `package.blood` |
| `--to` | the latest stable release |
| `--timeout` | 900 seconds for each `blood` command |
| `--toolchains` | a temporary folder; name one to keep the downloaded compilers |
| `--no-add-deps` | off: missing dependency entries are added |

Each run first removes the results of the last one. It stops if `--out` has files with these names that it may not have
written itself, or that Git tracks.

It exits with 0 when it finished (`status` in `report.json` is `up_to_date`, `clean` or `needs_work`), 1 when it failed itself
and 2 for wrong usage.

The project's code and tests run on your machine, without your environment variables but not in a sandbox.
A compiler that is already in the `--toolchains` folder is used without checking it again. The project's code runs as the
same user and could have changed it, so don't keep that folder between projects you don't trust.

### Missing dependency entries

Blood 0.0.26 refuses references to packages that `package.blood` doesn't list. The step adds `Dep { name: "x" }` for a
member of the workspace and `Dep { name: "x", source: .Blood }` for one of Blood's own packages, to `deps`, or to
`test_deps` when only tests use the package, and leaves the rest of the file as it is. It never adds powers such as
`caps` or `allow_ffi`, and never changes an existing entry. What needs powers, is another kind of package, or is refused
by the compiler is undone and listed as work left to do by hand. `added_deps` in `report.json` and the pull request text
list every added entry. When the project is one member of a workspace, only `package.blood` files in its own folder are
edited. `--no-add-deps` turns the step off.

## Develop

You need Docker. `dev/blood test` runs the tests with the pinned compiler.

## License

[MIT](LICENSE)

<sub>The artwork is original. Its lettering uses Anton and IBM Plex Mono (SIL Open Font License).</sub>
