<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="claude-bootstrap" width="430">
</picture>

### Crea la configurazione di Claude Code con un comando e la rimuove con un altro.

`claude-bootstrap` esamina il tuo progetto, mostra i segnali trovati e i file che scriverebbe, e chiede prima di scrivere. Crea `CLAUDE.md`, una base di permessi in `.claude/settings.json`, le skill del profilo che scegli e, in cinque dei sei profili, regole per percorso.

![status](https://img.shields.io/badge/status-stable-3fb950?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21894809.svg)](https://doi.org/10.5281/zenodo.21894809)
[![PyPI](https://img.shields.io/pypi/v/claude-bootstrap?style=flat-square)](https://pypi.org/project/claude-bootstrap/)
![python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![license](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)
![tests](https://img.shields.io/badge/tests-321%20collected-3fb950?style=flat-square)
![skills](https://img.shields.io/badge/skills-25%20pinned%20%C2%B7%205%20first--party%20%C2%B7%201%20edited%20SKILL.md-7C5CFF?style=flat-square)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18539/badge)](https://www.bestpractices.dev/projects/18539)

[Perché](#perché-esiste) · [Installazione](#installazione) · [Avvio rapido](#avvio-rapido) · [Profili](#profili) · [Cosa ottieni](#cosa-ottieni) · [Documentazione](docs/) · [Contribuire](CONTRIBUTING.md) · [Pagina del progetto](https://ulissesflores.com/it/repositorios/claude-bootstrap)

<br/>

<img src="docs/assets/demo.gif" alt="claude-bootstrap init: rilevamento, piano, installazione, disinstallazione" width="860">

🌐 [English](README.md) · [Português](README.pt-br.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

</div>

## Perché esiste

Claude Code include il proprio `/init`, che scrive un `CLAUDE.md`, e una configurazione interattiva, attivata con `CLAUDE_CODE_NEW_INIT=1`, che propone anche skill e hook. `claude-bootstrap` **non li sostituisce**. Risponde a un'altra esigenza: la stessa base, ripetuta in più repository.

| | `/init` predefinito | `claude-bootstrap` |
|---|---|---|
| **Scrive** | un `CLAUDE.md`, dopo aver esplorato il tuo codice | `CLAUDE.md`, `PROJECT-STATE.md` e l'albero `.claude/` di un **profilo** |
| **Permessi** | non li scrive | i **permessi e divieti** predefiniti in `settings.json` |
| **Skill / regole** | non le installa | le skill del profilo, con il testo delle licenze, e le sue regole |
| **Rimozione** | a mano | `uninstall`, a partire da un manifesto con un hash per file |

Usa `/init` per un `CLAUDE.md` ricavato dal tuo codice. Usa `claude-bootstrap` per una base che ripeti e puoi rimuovere. Altro in [`docs/02-state-of-the-art.md`](docs/02-state-of-the-art.md), sezione 7.2 (in inglese).

## Cosa ottieni

- 🔎 **Mostra i segnali.** `detect` stampa ciò che ha trovato e il profilo che suggerisce: con `torch` in `pyproject.toml`, suggerisce `data-science`. Si basa su nomi di file e parole, quindi può sbagliare. In modalità interattiva scegli tu il profilo, a meno che non ne trovi due o più; `--profile` lo imposta direttamente.
- ✋ **Chiede prima di scrivere.** `init` fa una breve intervista, mostra il piano e chiede `[y/N]`; se rispondi di no, non scrive nulla. `--yes` salta il piano e quella domanda, non l'intervista. In CI, usa `--non-interactive`.
- 🧱 **Scrive i file.** `CLAUDE.md` (obiettivo: fino a 60 righe), `PROJECT-STATE.md`, `settings.json`, le skill e le regole del profilo, ed esempi di `CLAUDE.md` per le sottocartelle.
- ♻️ **Si può ripetere e annullare.** Rieseguire `init` mantiene i file che esistono, a meno che tu non usi `--force`, e aggiunge a `.gitignore` solo i pattern mancanti. Dove un file è diverso, `update` scrive la sua versione accanto alla tua, come `<file>.new`, e mantiene la proposta che hai modificato. `uninstall` rimuove ciò che l'installazione ha scritto e **mantiene i file che hai modificato**. In `.gitignore` toglie solo il proprio blocco; se hai modificato l'interno del blocco, il blocco resta. Ciò che si raggiunge tramite un link simbolico resta dov'è.
- 📦 **Dice da dove viene ogni skill.** I profili contengono 30 skill: 25 copiate da tre repository pubblici, ognuna legata a un commit fisso, e 5 scritte qui. Ognuna è accompagnata dal testo della licenza, MIT o Apache-2.0. `scripts/verify-skill-provenance.py` confronta il `SKILL.md` delle 25 con l'originale: 16 sono identici, 8 differiscono solo negli spazi e 1 (`api-design-reviewer`) è stato modificato qui, dove un UUID di esempio è diventato un segnaposto per superare la scansione dei segreti. Anche quattro script sono stati modificati qui, come indicano gli avvisi dei profili. Gli altri file di ogni skill restano fuori da questo confronto, che la CI ripete ogni settimana.
- 🧹 **Lascia a te il controllo.** Impostazioni, istruzioni e regole sono testo modificabile. Alcune skill contengono anche script. `claude-bootstrap skill remove NOME` cancella una skill.

## Installazione

**La versione 1.0.0, quella su PyPI, può cancellare ciò che hai scritto** quando aggiorna o disinstalla: righe di `.gitignore`, file identici ai suoi modelli, e proposte `<file>.new` o skill che hai modificato. `v1.0.0-rc1` ha lo stesso codice. La correzione è su `main`, ancora senza una versione pubblicata. Se hai installato con una di queste, copia prima quei file: il suo registro di ciò che ha scritto è incompleto, e una versione più nuova non può ripararlo.

Installa da `main`, che contiene la correzione descritta sopra:

```bash
uv tool install git+https://github.com/ulissesflores/claude-bootstrap
# pipx install git+https://github.com/ulissesflores/claude-bootstrap
```

Il pacchetto su PyPI è la versione **1.0.0**, pubblicata il 2026-08-11. `uv tool install claude-bootstrap`, `pipx install claude-bootstrap`, `pip install claude-bootstrap` e [`install.sh`](install.sh) installano quella versione, senza la correzione. Anche `main` riporta `v1.0.0`, perché non è stata pubblicata una versione più recente.

Richiede **Python 3.11 o successivo**.

## Avvio rapido

```bash
# 1. (facoltativo) vedere i segnali di questo progetto; non scrive nulla
claude-bootstrap detect

# 2. intervista, piano, conferma, installazione
claude-bootstrap init --profile data-science

# 3. controllare l'installazione (13 controlli)
claude-bootstrap doctor

# hai cambiato idea? rimuove ciò che è stato installato, mantiene ciò che hai modificato
claude-bootstrap uninstall
```

`claude-bootstrap init --check` mostra quali file verrebbero creati e non scrive nulla nel progetto. Il manifesto è l'unico file che manca in quell'elenco.

## Profili

Un repository con una sola tecnologia riceve un profilo. Quando il rilevamento trova due o più profili in un **monorepo**, `init` ne installa l'unione; non esamina tutte le cartelle. Ogni profilo che contiene skill indica l'origine di ciascuna nel proprio `NOTICE.md`.

| Profilo | Skill | Origine |
|---|---|---|
| `universal-software` | 5 | scritte qui, MIT |
| `academic` | 3 | `K-Dense-AI/scientific-agent-skills` (MIT) |
| `data-science` | 6 | `alirezarezvani/claude-skills` (MIT) |
| `frontend` | 7 | 3 `anthropics/skills` (Apache-2.0) + 4 `alirezarezvani/claude-skills` (MIT) |
| `devops` | 5 | `alirezarezvani/claude-skills` (MIT) |
| `backend` | 4 | `alirezarezvani/claude-skills` (MIT) |

`detect` legge nomi di file e dipendenze: `*.tex` indica academic, `torch` o `tensorflow` indicano data-science, `package.json` con `tsconfig` indica frontend, un framework web indica backend, `*.tf` o `Chart.yaml` indicano devops. In un monorepo con, per esempio, `frontend/` e `backend/`, `init` scrive un solo `.claude/` nella radice, con i permessi, le skill e le regole di entrambi, e un breve `CLAUDE.md` in ognuna di quelle cartelle. Il rilevamento non combina `academic` con altri profili. Dettagli in [`docs/05-profiles.md`](docs/05-profiles.md) (in inglese).

<div align="center"><img src="docs/assets/detect.gif" alt="claude-bootstrap detect su quattro tipi di progetto" width="640"></div>

## Cosa viene installato

```text
tuo-progetto/
├── CLAUDE.md                      # istruzioni del progetto
├── PROJECT-STATE.md               # stato del progetto, che aggiorni tu
├── .gitignore                     # le tue righe, più i pattern mancanti
└── .claude/
    ├── settings.json              # permessi e divieti
    ├── skills/<name>/             # skill del profilo
    ├── rules/<name>.md            # regole per percorso, se il profilo le ha
    └── .bootstrap-manifest.json   # ciò che è stato installato, per `uninstall`
```

Questo è il nucleo. L'installazione scrive anche `.mcp.json.example`, esempi di `CLAUDE.md` nelle sottocartelle e, in alcuni profili, agenti.

## Distribuzione

Ogni profilo è anche un **plugin di Claude Code**, elencato in [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json); le sue skill si possono quindi installare con `/plugin install` e attivare in `/plugin`.

## Documentazione

Indice completo, in inglese: [`docs/`](docs/).

| Vuoi… | Leggi |
|---|---|
| Capire l'architettura e il flusso | [`00-overview`](docs/00-overview.md) · [`06-bootstrap-flow`](docs/06-bootstrap-flow.md) |
| Confrontare con la specifica di Claude Code | [`01-canonical-anthropic`](docs/01-canonical-anthropic.md) · [`02-state-of-the-art`](docs/02-state-of-the-art.md) |
| Evitare errori comuni | [`03-anti-patterns`](docs/03-anti-patterns.md) |
| Lavorare con skill e profili | [`04-skills-curated`](docs/04-skills-curated.md) · [`05-profiles`](docs/05-profiles.md) |
| Cercare un termine o risolvere un problema | [`07-glossary`](docs/07-glossary.md) · [`08-faq`](docs/08-faq.md) |

## Contribuire

Issue e pull request sono benvenute. Esegui `uv sync --extra dev` per preparare l'ambiente, e `uv run python -m pytest` e `uv run pre-commit run --all-files` prima di inviare. I commit seguono [Conventional Commits](https://www.conventionalcommits.org). Vedi [`CONTRIBUTING.md`](CONTRIBUTING.md) e il [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md).

## Licenza

[MIT](LICENSE) © [Carlos Ulisses Flores](https://ulissesflores.com). Le skill copiate da altri repository mantengono le loro licenze, MIT o Apache-2.0: vedi il `NOTICE.md` di ogni profilo e il `LICENSE.txt` di ogni skill. Le skill di `universal-software` sono MIT. Funziona con [`superpowers`](https://github.com/obra/superpowers) quando lo hai installato. Nessun profilo include le sue skill; `claude-bootstrap skill add NAME` può prenderle da lì.
