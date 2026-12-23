<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="claude-bootstrap" width="430">
</picture>

### Scaffold a Claude Code setup with one command, and take it back out with another.

`claude-bootstrap` looks at your project, shows the signals it found and the files it would write, and asks before writing. It emits `CLAUDE.md`, a permissions baseline in `.claude/settings.json`, the skills of the profile you choose and, in five of the six profiles, path-scoped rules.

![status](https://img.shields.io/badge/status-stable-3fb950?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21894809.svg)](https://doi.org/10.5281/zenodo.21894809)
[![PyPI](https://img.shields.io/pypi/v/claude-bootstrap?style=flat-square)](https://pypi.org/project/claude-bootstrap/)
![python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![license](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)
![tests](https://img.shields.io/badge/tests-321%20collected-3fb950?style=flat-square)
![skills](https://img.shields.io/badge/skills-25%20pinned%20%C2%B7%205%20first--party%20%C2%B7%201%20edited%20SKILL.md-7C5CFF?style=flat-square)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18539/badge)](https://www.bestpractices.dev/projects/18539)

[Why](#why-it-exists) · [Install](#install) · [Quick start](#quick-start) · [Profiles](#profiles) · [What you get](#what-you-get) · [Docs](docs/) · [Contributing](CONTRIBUTING.md) · [Project page](https://ulissesflores.com/en/repositorios/claude-bootstrap)

<br/>

<img src="docs/assets/demo.gif" alt="claude-bootstrap init: detection, plan, installation, uninstall" width="860">

🌐 **English** · [Português](README.pt-br.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

## Why it exists

Claude Code ships its own `/init`, which writes a `CLAUDE.md`, plus an interactive setup behind `CLAUDE_CODE_NEW_INIT=1` that also proposes skills and hooks. `claude-bootstrap` is **not a replacement**. It covers another need: the same baseline, repeated across many repositories.

| | Default `/init` | `claude-bootstrap` |
|---|---|---|
| **Writes** | a `CLAUDE.md`, after exploring your code | `CLAUDE.md`, `PROJECT-STATE.md` and the `.claude/` tree of a **profile** |
| **Permissions** | does not write them | an allow/deny **baseline** in `settings.json` |
| **Skills / rules** | does not install them | the skills of the profile, with their license texts, and its rules |
| **Removal** | by hand | `uninstall`, from a manifest with one hash per file |

Use `/init` for a `CLAUDE.md` drawn from your code. Use `claude-bootstrap` for a baseline you repeat and can remove. More in [`docs/02-state-of-the-art.md`](docs/02-state-of-the-art.md), section 7.2.

## What you get

- 🔎 **Shows its signals.** `detect` prints what it found and the profile it suggests: with `torch` in `pyproject.toml`, it suggests `data-science`. It goes by file names and keywords, so it can be wrong. In an interactive run you choose the profile, unless it finds two or more; `--profile` sets it directly.
- ✋ **Asks before writing.** `init` runs a short interview, shows the plan and asks `[y/N]`; answer no and it writes nothing. `--yes` skips the plan and that question, not the interview. In CI, use `--non-interactive`.
- 🧱 **Writes the files.** `CLAUDE.md` (aim: up to 60 lines), `PROJECT-STATE.md`, `settings.json`, the skills and rules of the profile, and example `CLAUDE.md` files for subdirectories.
- ♻️ **Can be repeated and undone.** Running `init` again keeps the files that exist, unless you pass `--force`, and only adds the patterns missing from `.gitignore`. Where a file differs, `update` writes its version beside yours, as `<file>.new`, and keeps a proposal you edited. `uninstall` removes what the installation wrote and **keeps the files you edited**. In `.gitignore` it takes out only its own block; if you edited inside the block, the block stays. Anything reached through a symbolic link is left in place.
- 📦 **Says where each skill came from.** The profiles carry 30 skills: 25 copied from three public repositories, each tied to a fixed commit, and 5 written here. Each one ships with its license text, MIT or Apache-2.0. `scripts/verify-skill-provenance.py` compares the `SKILL.md` of the 25 with the original: 16 are identical, 8 differ only in whitespace, and 1 (`api-design-reviewer`) was edited here, where an example UUID became a placeholder to pass the secret scan. Four scripts were edited here too, as the profile notices say. The other files of each skill are outside that comparison, which CI repeats every week.
- 🧹 **Leaves you in charge.** Settings, instructions and rules are editable text. Some skills also carry scripts. `claude-bootstrap skill remove NAME` deletes one skill.

## Install

**Version 1.0.0, the one on PyPI, can delete what you wrote** when it updates or uninstalls: `.gitignore` lines, files identical to its templates, and `<file>.new` proposals or skills you edited. `v1.0.0-rc1` has the same code. The fix is on `main`, with no release yet. If you installed with one of them, copy those files first: its record of what it wrote is incomplete, and a newer version cannot repair it.

Install from `main`, which has the fix described above:

```bash
uv tool install git+https://github.com/ulissesflores/claude-bootstrap
# pipx install git+https://github.com/ulissesflores/claude-bootstrap
```

The PyPI package is version **1.0.0**, published on 2026-08-11. `uv tool install claude-bootstrap`, `pipx install claude-bootstrap`, `pip install claude-bootstrap` and [`install.sh`](install.sh) all install that version, without the fix. `main` also reports `v1.0.0`, because no newer version has been released.

Requires **Python 3.11 or later**.

## Quick start

```bash
# 1. (optional) see the signals in this project; writes nothing
claude-bootstrap detect

# 2. interview, plan, confirmation, installation
claude-bootstrap init --profile data-science

# 3. check the installation (13 checks)
claude-bootstrap doctor

# changed your mind? removes what was installed, keeps what you edited
claude-bootstrap uninstall
```

`claude-bootstrap init --check` shows which files would be created and writes nothing to the project. The manifest is the one file missing from that list.

## Profiles

A repository with one stack gets one profile. When detection finds two or more profiles in a **monorepo**, `init` installs their union; it does not search every folder. Each profile that carries skills lists the origin of each one in its `NOTICE.md`.

| Profile | Skills | Origin |
|---|---|---|
| `universal-software` | 5 | written here, MIT |
| `academic` | 3 | `K-Dense-AI/scientific-agent-skills` (MIT) |
| `data-science` | 6 | `alirezarezvani/claude-skills` (MIT) |
| `frontend` | 7 | 3 `anthropics/skills` (Apache-2.0) + 4 `alirezarezvani/claude-skills` (MIT) |
| `devops` | 5 | `alirezarezvani/claude-skills` (MIT) |
| `backend` | 4 | `alirezarezvani/claude-skills` (MIT) |

`detect` reads file names and dependencies: `*.tex` points to academic, `torch` or `tensorflow` to data-science, `package.json` with `tsconfig` to frontend, a web framework to backend, `*.tf` or `Chart.yaml` to devops. For a monorepo with, say, `frontend/` and `backend/`, `init` writes a single `.claude/` at the root, with the permissions, skills and rules of both, and a short `CLAUDE.md` in each of those folders. Detection does not combine `academic` with other profiles. Details in [`docs/05-profiles.md`](docs/05-profiles.md).

<div align="center"><img src="docs/assets/detect.gif" alt="claude-bootstrap detect on four types of project" width="640"></div>

## What gets installed

```text
your-project/
├── CLAUDE.md                      # project instructions
├── PROJECT-STATE.md               # project state, which you keep up to date
├── .gitignore                     # your lines, plus the missing patterns
└── .claude/
    ├── settings.json              # allow and deny permissions
    ├── skills/<name>/             # skills of the profile
    ├── rules/<name>.md            # rules by path, when the profile has them
    └── .bootstrap-manifest.json   # what was installed, for `uninstall`
```

This is the core. The installation also writes `.mcp.json.example`, `CLAUDE.md` examples in subdirectories and, in some profiles, agents.

## Distribution

Each profile is also a **Claude Code plugin**, listed in [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), so its skills can be installed with `/plugin install` and turned on in `/plugin`.

## Docs

Full index: [`docs/`](docs/).

| You want to… | Read |
|---|---|
| Understand the architecture and the flow | [`00-overview`](docs/00-overview.md) · [`06-bootstrap-flow`](docs/06-bootstrap-flow.md) |
| Compare with the Claude Code specification | [`01-canonical-anthropic`](docs/01-canonical-anthropic.md) · [`02-state-of-the-art`](docs/02-state-of-the-art.md) |
| Avoid common mistakes | [`03-anti-patterns`](docs/03-anti-patterns.md) |
| Work with skills and profiles | [`04-skills-curated`](docs/04-skills-curated.md) · [`05-profiles`](docs/05-profiles.md) |
| Look up a term or solve a problem | [`07-glossary`](docs/07-glossary.md) · [`08-faq`](docs/08-faq.md) |

## Contributing

Issues and pull requests are welcome. Run `uv sync --extra dev` to set up, and `uv run python -m pytest` and `uv run pre-commit run --all-files` before you submit. Commits follow [Conventional Commits](https://www.conventionalcommits.org). See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © [Carlos Ulisses Flores](https://ulissesflores.com). The skills copied from other repositories keep their licenses, MIT or Apache-2.0: see the `NOTICE.md` of each profile and the `LICENSE.txt` in each skill. The skills in `universal-software` are MIT. It works with [`superpowers`](https://github.com/obra/superpowers) when you have it installed. No profile includes its skills; `claude-bootstrap skill add NAME` can fetch them from there.
