<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuire a claude-bootstrap

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie di essere qui. Che tu stia correggendo un refuso, curando una skill o aggiungendo un profilo, i contributi sono benvenuti e questa guida rende il percorso evidente.

> [!NOTE]
> `v1.0.0`: il repository è pubblico; i link a issue/PR qui sotto sono attivi.

## Modi per contribuire

- 🐛 **Segnalare un bug**: [modello di segnalazione bug](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=bug_report.yml) (includi l'output di `claude-bootstrap version` + `doctor`).
- 💡 **Proporre una funzionalità**: [richiesta di funzionalità](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=feature_request.yml) **prima** di scrivere codice; descrivi il *problema*, non solo la soluzione.
- ✨ **Buone prime issue**: cerca l'etichetta [`good first issue`](https://github.com/ulissesflores/claude-bootstrap/labels/good%20first%20issue).
- 📚 **Migliorare la documentazione**: correzioni e miglioramenti di chiarezza sono sempre benvenuti.
- 🧩 **Aggiungere un profilo o una skill**: vedi le guide pratiche qui sotto.

## Configurazione per lo sviluppo

Richiede **Python 3.11+** e [`uv`](https://docs.astral.sh/uv/) (consigliato).

```bash
git clone https://github.com/ulissesflores/claude-bootstrap
cd claude-bootstrap
uv sync --extra dev          # installs the package + jinja2/pyyaml/questionary/rich + pytest/pre-commit

uv run pytest                # the test suite (expect green)
uv run pre-commit run --all-files
uv run claude-bootstrap init --profile=universal-software --check   # dry-run the CLI
```

Non hai `uv`? Anche `pip install -e ".[dev]"` funziona.

## Pull request

1. **Apri prima una issue** per le modifiche non banali (più di 20 righe o nuovo comportamento), per evitare PR a sorpresa.
2. **Crea il branch da `main`**: `git checkout -b feat/your-feature`.
3. **Scrivi i test** per il nuovo comportamento (usiamo il TDD; non ridurre la copertura).
4. **Esegui i controlli in locale** prima di fare il push (vedi la lista di controllo).
5. **[Conventional Commits](https://www.conventionalcommits.org/)**: `feat:` · `fix:` · `docs:` · `refactor:` · `chore:` · `test:`.

### Lista di controllo della PR

- [ ] `uv run pytest` — tutto verde
- [ ] `uv run pre-commit run --all-files` — pulito
- [ ] `bash scripts/validate-refs.sh` — nessun nuovo link morto (eseguilo con accesso alla rete)
- [ ] Hai toccato qualcosa in `claude_bootstrap/templates/`? `uv build && python3
      scripts/verify-wheel-tracked.py` — la build legge il filesystem, non git, quindi
      un file residuo non tracciato da Git lì verrebbe pubblicato senza attribuzione
- [ ] `CHANGELOG.md` aggiornato sotto `[Unreleased]`
- [ ] Documentazione aggiornata se il comportamento è cambiato
- [ ] Messaggio di commit nel formato Conventional Commit

## Guida di stile

| Area | Regola |
|---|---|
| Python | `ruff` + `ruff-format`, `line-length = 110`, target `py311` (lo impone pre-commit) |
| Shell | senza avvisi di `shellcheck`; niente `set +e` senza giustificazione |
| Markdown | GFM / compatibile con Typora; solo tabelle con pipe, **niente ASCII per disegnare riquadri**; callout di GitHub (`> [!NOTE]`) |
| Identificatori | Inglese (`def install_profile`, non `def instala_perfil`) |
| Prosa | Inglese per impostazione predefinita; PT-BR consentito per il contesto specifico del progetto |
| Riferimenti | ogni affermazione esterna ha un URL verificabile — `scripts/validate-refs.sh` deve passare |
| `CLAUDE.md` | ≤60 righe quando possibile, al massimo ~140-150 — dividilo in `.claude/rules/<scope>*.md` se cresce |

## Aggiungere un profilo

Guida completa: [`docs/05-profiles.md`](../05-profiles.md) §7. In breve:

1. Crea `claude_bootstrap/templates/profiles/<name>/profile.yaml` (`name`, `description`, `version` obbligatori; `skills`/`rules`/`settings_overrides` facoltativi).
2. Includi le skill in `skills/` con un `NOTICE.md` (provenienza per ogni skill) se le ridistribuisci.
3. Registra l'euristica di rilevamento in `claude_bootstrap/detect.py` (`infer_profile`) e il nome in `interview.py` (`PROFILES`).
4. Aggiungi un `test_init_with_<name>_profile` che rispecchi quelli esistenti in `tests/test_install.py`.

## Aggiungere una skill

Guida completa: [`docs/04-skills-curated.md`](../04-skills-curated.md) §7.

1. Aggiungi la voce in `claude_bootstrap/registry/skills.yaml` (`name`, `description`, `source`, `tier`, `profiles`, `last_validated_at`).
2. Sorgente `local` → aggiungi `SKILL.md` sotto il profilo; sorgente `github` → assicurati che URL + percorso si risolvano.
3. Valida: `uv run claude-bootstrap skill validate` + `bash scripts/validate-refs.sh`.
4. Se includi da upstream, fissa la versione e verifica il contenuto con `scripts/verify-skill-provenance.py` e registra la provenienza nel `NOTICE.md` del profilo.

## Processo di release

Solo per i maintainer: vedi [`RELEASE.md`](../../RELEASE.md).

## Codice di Condotta e sicurezza

Partecipando accetti il [Contributor Covenant](../../.github/CODE_OF_CONDUCT.md). Per le segnalazioni di sicurezza riservate, vedi [`SECURITY.md`](../../.github/SECURITY.md).

## Domande

[GitHub Discussions](https://github.com/ulissesflores/claude-bootstrap/discussions) per domande, idee o per mostrare ciò che hai costruito.

La partecipazione è regolata dal [Codice di Condotta](../../.github/CODE_OF_CONDUCT.md).
