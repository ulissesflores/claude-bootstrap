<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir a claude-bootstrap

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por estar aquí. Tanto si corriges una errata, seleccionas y revisas una skill o añades un perfil, las contribuciones son bienvenidas, y esta guía deja el camino claro.

> [!NOTE]
> `v1.0.0`: el repositorio es público; los enlaces de issues/PR de abajo están activos.

## Formas de contribuir

- 🐛 **Informar de un bug**: [plantilla de informe de bug](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=bug_report.yml) (incluye la salida de `claude-bootstrap version` + `doctor`).
- 💡 **Proponer una funcionalidad**: [solicitud de funcionalidad](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=feature_request.yml) **antes** de programar; describe el *problema*, no solo la solución.
- ✨ **Buenas primeras issues**: busca la etiqueta [`good first issue`](https://github.com/ulissesflores/claude-bootstrap/labels/good%20first%20issue).
- 📚 **Mejorar la documentación**: las correcciones y las mejoras de claridad son siempre bienvenidas.
- 🧩 **Añadir un perfil o una skill**: consulta las guías prácticas de abajo.

## Configuración de desarrollo

Requiere **Python 3.11+** y [`uv`](https://docs.astral.sh/uv/) (recomendado).

```bash
git clone https://github.com/ulissesflores/claude-bootstrap
cd claude-bootstrap
uv sync --extra dev          # installs the package + jinja2/pyyaml/questionary/rich + pytest/pre-commit

uv run pytest                # the test suite (expect green)
uv run pre-commit run --all-files
uv run claude-bootstrap init --profile=universal-software --check   # dry-run the CLI
```

¿No tienes `uv`? `pip install -e ".[dev]"` también funciona.

## Pull requests

1. **Abre primero una issue** para cambios no triviales (más de 20 líneas o comportamiento nuevo), para evitar PRs sorpresa.
2. **Crea la rama desde `main`**: `git checkout -b feat/your-feature`.
3. **Escribe pruebas** para el comportamiento nuevo (usamos TDD; no reduzcas la cobertura).
4. **Ejecuta las comprobaciones obligatorias en local** antes de subir (consulta la lista de verificación).
5. **[Conventional Commits](https://www.conventionalcommits.org/)**: `feat:` · `fix:` · `docs:` · `refactor:` · `chore:` · `test:`.

### Lista de verificación del PR

- [ ] `uv run pytest` — todo en verde
- [ ] `uv run pre-commit run --all-files` — limpio
- [ ] `bash scripts/validate-refs.sh` — sin nuevos enlaces rotos (ejecútalo con acceso a la red)
- [ ] ¿Tocaste algo en `claude_bootstrap/templates/`? `uv build && python3
      scripts/verify-wheel-tracked.py` — la compilación lee el sistema de archivos, no git, así que
      un archivo residual sin seguimiento de Git allí se publicaría sin atribución
- [ ] `CHANGELOG.md` actualizado en `[Unreleased]`
- [ ] Documentación actualizada si cambió el comportamiento
- [ ] Mensaje de commit según Conventional Commits

## Guía de estilo

| Área | Regla |
|---|---|
| Python | `ruff` + `ruff-format`, `line-length = 110`, objetivo `py311` (lo impone pre-commit) |
| Shell | sin avisos de `shellcheck`; nada de `set +e` sin justificación |
| Markdown | GFM / compatible con Typora; solo tablas con pipe, **sin ASCII de dibujo de cajas**; callouts de GitHub (`> [!NOTE]`) |
| Identificadores | Inglés (`def install_profile`, no `def instala_perfil`) |
| Prosa | Inglés por defecto; se permite PT-BR para el contexto específico del proyecto |
| Referencias | toda afirmación externa tiene una URL verificable — `scripts/validate-refs.sh` debe pasar |
| `CLAUDE.md` | ≤60 líneas cuando sea posible, ~140-150 como máximo — divídelo en `.claude/rules/<scope>*.md` si crece |

## Añadir un perfil

Guía completa: [`docs/05-profiles.md`](../05-profiles.md) §7. En resumen:

1. Crea `claude_bootstrap/templates/profiles/<name>/profile.yaml` (`name`, `description`, `version` obligatorios; `skills`/`rules`/`settings_overrides` opcionales).
2. Incluye skills en `skills/` con un `NOTICE.md` (procedencia por skill) si se redistribuyen.
3. Registra la heurística de detección en `claude_bootstrap/detect.py` (`infer_profile`) y el nombre en `interview.py` (`PROFILES`).
4. Añade un `test_init_with_<name>_profile` que reproduzca los existentes en `tests/test_install.py`.

## Añadir una skill

Guía completa: [`docs/04-skills-curated.md`](../04-skills-curated.md) §7.

1. Añade la entrada en `claude_bootstrap/registry/skills.yaml` (`name`, `description`, `source`, `tier`, `profiles`, `last_validated_at`).
2. Fuente `local` → añade `SKILL.md` bajo el perfil; fuente `github` → asegúrate de que la URL + la ruta se resuelvan.
3. Valida: `uv run claude-bootstrap skill validate` + `bash scripts/validate-refs.sh`.
4. Si se incluye desde upstream, fija la versión y verifica el contenido con `scripts/verify-skill-provenance.py` y registra la procedencia en el `NOTICE.md` del perfil.

## Proceso de release

Solo para mantenedores: consulta [`RELEASE.md`](../../RELEASE.md).

## Código de Conducta y seguridad

Al participar aceptas el [Contributor Covenant](../../.github/CODE_OF_CONDUCT.md). Para informes de seguridad confidenciales, consulta [`SECURITY.md`](../../.github/SECURITY.md).

## Preguntas

[GitHub Discussions](https://github.com/ulissesflores/claude-bootstrap/discussions) para preguntas, ideas o para mostrar lo que has construido.

La participación se rige por el [Código de Conducta](../../.github/CODE_OF_CONDUCT.md).
