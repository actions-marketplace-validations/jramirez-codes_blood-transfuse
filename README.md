# blood-transfuse

Opens a tested upgrade pull request when a new [Blood](https://blood-lang.org) version ships.

**Status:** in development, not usable yet.

An independent community project, not part of Blood. Written in Blood, much of it by AI agents.

## Run it

You need Linux on x86_64 or arm64, `git`, `curl` and Clang 16 or newer. In a Git checkout without uncommitted changes:

```sh
blood-transfuse [PROJECT_DIR] [--from X.Y.Z] [--to X.Y.Z] [--out DIR] [--timeout SECONDS] [--toolchains DIR]
```

It upgrades a temporary copy of the committed project and never changes your checkout. It writes three files to `--out`
(default `.blood-transfuse`):

- `changes.patch`: apply it with `git apply` from the root of the repository. It is empty when nothing had to change, and
  `git apply` refuses an empty patch.
- `report.json`: every command, and which failures are new, already there, fixed or not judged.
- `pr_body.md`: the same for people, as a pull request text.

| Option | Default |
|---|---|
| `PROJECT_DIR` | the current folder; it can be a subfolder of the repository |
| `--from` | the `toolchain:` pin in `workspace.blood` or `package.blood` |
| `--to` | the latest stable release |
| `--timeout` | 900 seconds for each `blood` command |
| `--toolchains` | a temporary folder; name one to keep the downloaded compilers |

Each run first removes the results of the last one. It stops if `--out` has files with these names that it may not have
written itself, or that Git tracks.

It exits with 0 when it finished (`status` in `report.json` is `up_to_date`, `clean` or `needs_work`), 1 when it failed itself
and 2 for wrong usage.

The project's code and tests run on your machine, without your environment variables but not in a sandbox.
A compiler that is already in the `--toolchains` folder is used without checking it again. The project's code runs as the
same user and could have changed it, so don't keep that folder between projects you don't trust.

## Develop

You need Docker. `dev/blood test` runs the tests with the pinned compiler.

## License

[MIT](LICENSE)
