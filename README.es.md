<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="claude-bootstrap" width="430">
</picture>

### Monta la configuración de Claude Code con un comando y la retira con otro.

`claude-bootstrap` examina tu proyecto, muestra las señales que encontró y los archivos que escribiría, y pregunta antes de escribir. Crea `CLAUDE.md`, una base de permisos en `.claude/settings.json`, las skills del perfil que elijas y, en cinco de los seis perfiles, reglas por ruta.

![status](https://img.shields.io/badge/status-stable-3fb950?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21894809.svg)](https://doi.org/10.5281/zenodo.21894809)
[![PyPI](https://img.shields.io/pypi/v/claude-bootstrap?style=flat-square)](https://pypi.org/project/claude-bootstrap/)
![python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![license](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)
![tests](https://img.shields.io/badge/tests-321%20collected-3fb950?style=flat-square)
![skills](https://img.shields.io/badge/skills-25%20pinned%20%C2%B7%205%20first--party%20%C2%B7%201%20edited%20SKILL.md-7C5CFF?style=flat-square)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18539/badge)](https://www.bestpractices.dev/projects/18539)

[Por qué](#por-qué-existe) · [Instalación](#instalación) · [Inicio rápido](#inicio-rápido) · [Perfiles](#perfiles) · [Qué recibes](#qué-recibes) · [Documentación](docs/) · [Contribuir](CONTRIBUTING.md) · [Página del proyecto](https://ulissesflores.com/es/repositorios/claude-bootstrap)

<br/>

<img src="docs/assets/demo.gif" alt="claude-bootstrap init: detección, plan, instalación, desinstalación" width="860">

🌐 [English](README.md) · [Português](README.pt-br.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

## Por qué existe

Claude Code trae su propio `/init`, que escribe un `CLAUDE.md`, y una configuración interactiva, activada con `CLAUDE_CODE_NEW_INIT=1`, que también propone skills y hooks. `claude-bootstrap` **no los sustituye**. Atiende otra necesidad: la misma base, repetida en varios repositorios.

| | `/init` predeterminado | `claude-bootstrap` |
|---|---|---|
| **Escribe** | un `CLAUDE.md`, después de explorar tu código | `CLAUDE.md`, `PROJECT-STATE.md` y el árbol `.claude/` de un **perfil** |
| **Permisos** | no los escribe | los **permisos y bloqueos** predeterminados en `settings.json` |
| **Skills / reglas** | no las instala | las skills del perfil, con el texto de sus licencias, y sus reglas |
| **Eliminación** | a mano | `uninstall`, a partir de un manifiesto con un hash por archivo |

Usa `/init` para un `CLAUDE.md` sacado de tu código. Usa `claude-bootstrap` para una base que repites y puedes quitar. Más en [`docs/02-state-of-the-art.md`](docs/02-state-of-the-art.md), sección 7.2 (en inglés).

## Qué recibes

- 🔎 **Muestra las señales.** `detect` imprime lo que encontró y el perfil que sugiere: con `torch` en `pyproject.toml`, sugiere `data-science`. Se guía por nombres de archivos y palabras, así que puede equivocarse. En modo interactivo eliges tú el perfil, salvo que encuentre dos o más; `--profile` lo fija directamente.
- ✋ **Pregunta antes de escribir.** `init` hace una entrevista corta, muestra el plan y pregunta `[y/N]`; si respondes que no, no escribe nada. `--yes` omite el plan y esa pregunta, no la entrevista. En CI, usa `--non-interactive`.
- 🧱 **Escribe los archivos.** `CLAUDE.md` (objetivo: hasta 60 líneas), `PROJECT-STATE.md`, `settings.json`, las skills y las reglas del perfil, y ejemplos de `CLAUDE.md` para subcarpetas.
- ♻️ **Se puede repetir y deshacer.** Ejecutar `init` otra vez conserva los archivos que existen, salvo que uses `--force`, y solo añade a `.gitignore` los patrones que faltan. Donde un archivo difiere, `update` escribe su versión junto a la tuya, como `<archivo>.new`, y conserva la propuesta que editaste. `uninstall` elimina lo que la instalación escribió y **conserva los archivos que editaste**. En `.gitignore` quita solo su propio bloque; si editaste dentro del bloque, el bloque se queda. Lo que se alcanza por un enlace simbólico se deja donde está.
- 📦 **Dice de dónde vino cada skill.** Los perfiles traen 30 skills: 25 copiadas de tres repositorios públicos, cada una ligada a un commit fijo, y 5 escritas aquí. Cada una viene con el texto de su licencia, MIT o Apache-2.0. `scripts/verify-skill-provenance.py` compara el `SKILL.md` de las 25 con el original: 16 son idénticos, 8 difieren solo en espacios y 1 (`api-design-reviewer`) se editó aquí, donde un UUID de ejemplo pasó a ser un marcador para superar el análisis de secretos. También se editaron aquí cuatro scripts, como indican los avisos de los perfiles. Los demás archivos de cada skill quedan fuera de esa comparación, que el CI repite cada semana.
- 🧹 **Deja el control en tus manos.** Configuración, instrucciones y reglas son texto editable. Algunas skills también traen scripts. `claude-bootstrap skill remove NOMBRE` borra una skill.

## Instalación

**La versión 1.0.0, la que está en PyPI, puede borrar lo que escribiste** al actualizar o desinstalar: líneas de `.gitignore`, archivos idénticos a sus plantillas, y propuestas `<archivo>.new` o skills que editaste. `v1.0.0-rc1` tiene el mismo código. La corrección está en `main`, aún sin versión publicada. Si instalaste con una de ellas, copia antes esos archivos: su registro de lo que escribió está incompleto, y una versión más nueva no lo repara.

Instala desde `main`, que tiene la corrección descrita arriba:

```bash
uv tool install git+https://github.com/ulissesflores/claude-bootstrap
# pipx install git+https://github.com/ulissesflores/claude-bootstrap
```

El paquete de PyPI es la versión **1.0.0**, publicada el 2026-08-11. `uv tool install claude-bootstrap`, `pipx install claude-bootstrap`, `pip install claude-bootstrap` e [`install.sh`](install.sh) instalan esa versión, sin la corrección. `main` también informa `v1.0.0`, porque no se ha publicado ninguna versión más nueva.

Requiere **Python 3.11 o posterior**.

## Inicio rápido

```bash
# 1. (opcional) ver las señales de este proyecto; no escribe nada
claude-bootstrap detect

# 2. entrevista, plan, confirmación, instalación
claude-bootstrap init --profile data-science

# 3. comprobar la instalación (13 comprobaciones)
claude-bootstrap doctor

# ¿cambiaste de idea? elimina lo instalado, conserva lo que editaste
claude-bootstrap uninstall
```

`claude-bootstrap init --check` muestra qué archivos se crearían y no escribe nada en el proyecto. El manifiesto es el único archivo que falta en esa lista.

## Perfiles

Un repositorio con una sola tecnología recibe un perfil. Cuando la detección encuentra dos o más perfiles en un **monorepo**, `init` instala su unión; no recorre todas las carpetas. Cada perfil que trae skills indica el origen de cada una en su `NOTICE.md`.

| Perfil | Skills | Origen |
|---|---|---|
| `universal-software` | 5 | escritas aquí, MIT |
| `academic` | 3 | `K-Dense-AI/scientific-agent-skills` (MIT) |
| `data-science` | 6 | `alirezarezvani/claude-skills` (MIT) |
| `frontend` | 7 | 3 `anthropics/skills` (Apache-2.0) + 4 `alirezarezvani/claude-skills` (MIT) |
| `devops` | 5 | `alirezarezvani/claude-skills` (MIT) |
| `backend` | 4 | `alirezarezvani/claude-skills` (MIT) |

`detect` lee nombres de archivos y dependencias: `*.tex` apunta a academic, `torch` o `tensorflow` a data-science, `package.json` con `tsconfig` a frontend, un framework web a backend, `*.tf` o `Chart.yaml` a devops. En un monorepo con, por ejemplo, `frontend/` y `backend/`, `init` escribe un solo `.claude/` en la raíz, con los permisos, skills y reglas de ambos, y un `CLAUDE.md` corto en cada una de esas carpetas. La detección no combina `academic` con otros perfiles. Detalles en [`docs/05-profiles.md`](docs/05-profiles.md) (en inglés).

<div align="center"><img src="docs/assets/detect.gif" alt="claude-bootstrap detect en cuatro tipos de proyecto" width="640"></div>

## Qué se instala

```text
tu-proyecto/
├── CLAUDE.md                      # instrucciones del proyecto
├── PROJECT-STATE.md               # estado del proyecto, que tú mantienes al día
├── .gitignore                     # tus líneas, más los patrones que faltan
└── .claude/
    ├── settings.json              # permisos y bloqueos
    ├── skills/<name>/             # skills del perfil
    ├── rules/<name>.md            # reglas por ruta, cuando el perfil las tiene
    └── .bootstrap-manifest.json   # lo que se instaló, para `uninstall`
```

Este es el núcleo. La instalación también escribe `.mcp.json.example`, ejemplos de `CLAUDE.md` en subcarpetas y, en algunos perfiles, agentes.

## Distribución

Cada perfil es también un **plugin de Claude Code**, incluido en [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json); así, sus skills se pueden instalar con `/plugin install` y activar en `/plugin`.

## Documentación

Índice completo, en inglés: [`docs/`](docs/).

| Quieres… | Lee |
|---|---|
| Entender la arquitectura y el flujo | [`00-overview`](docs/00-overview.md) · [`06-bootstrap-flow`](docs/06-bootstrap-flow.md) |
| Comparar con la especificación de Claude Code | [`01-canonical-anthropic`](docs/01-canonical-anthropic.md) · [`02-state-of-the-art`](docs/02-state-of-the-art.md) |
| Evitar errores comunes | [`03-anti-patterns`](docs/03-anti-patterns.md) |
| Trabajar con skills y perfiles | [`04-skills-curated`](docs/04-skills-curated.md) · [`05-profiles`](docs/05-profiles.md) |
| Buscar un término o resolver un problema | [`07-glossary`](docs/07-glossary.md) · [`08-faq`](docs/08-faq.md) |

## Contribuir

Los issues y pull requests son bienvenidos. Ejecuta `uv sync --extra dev` para preparar el entorno, y `uv run python -m pytest` y `uv run pre-commit run --all-files` antes de enviar. Los commits siguen [Conventional Commits](https://www.conventionalcommits.org). Consulta [`CONTRIBUTING.md`](CONTRIBUTING.md) y el [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md).

## Licencia

[MIT](LICENSE) © [Carlos Ulisses Flores](https://ulissesflores.com). Las skills copiadas de otros repositorios conservan sus licencias, MIT o Apache-2.0: consulta el `NOTICE.md` de cada perfil y el `LICENSE.txt` de cada skill. Las skills de `universal-software` son MIT. Funciona con [`superpowers`](https://github.com/obra/superpowers) cuando lo tienes instalado. Ningún perfil incluye sus skills; `claude-bootstrap skill add NAME` puede traerlas de allí.
