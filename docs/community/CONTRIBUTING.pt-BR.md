<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir para o claude-bootstrap

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por estar aqui. Seja para corrigir um erro de digitação, fazer a curadoria de uma skill ou adicionar um perfil, as contribuições são bem-vindas, e este guia deixa o caminho óbvio.

> [!NOTE]
> `v1.0.0`: o repositório é público; os links de issue/PR abaixo estão ativos.

## Formas de contribuir

- 🐛 **Relatar um bug**: [modelo de relato de bug](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=bug_report.yml) (inclua a saída de `claude-bootstrap version` + `doctor`).
- 💡 **Propor uma funcionalidade**: [solicitação de funcionalidade](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=feature_request.yml) **antes** de programar; descreva o *problema*, não apenas a solução.
- ✨ **Boas primeiras issues**: procure o rótulo [`good first issue`](https://github.com/ulissesflores/claude-bootstrap/labels/good%20first%20issue).
- 📚 **Melhorar a documentação**: correções e ganhos de clareza são sempre bem-vindos.
- 🧩 **Adicionar um perfil ou uma skill**: veja os passo a passo abaixo.

## Configuração de desenvolvimento

Requer **Python 3.11+** e [`uv`](https://docs.astral.sh/uv/) (recomendado).

```bash
git clone https://github.com/ulissesflores/claude-bootstrap
cd claude-bootstrap
uv sync --extra dev          # installs the package + jinja2/pyyaml/questionary/rich + pytest/pre-commit

uv run pytest                # the test suite (expect green)
uv run pre-commit run --all-files
uv run claude-bootstrap init --profile=universal-software --check   # dry-run the CLI
```

Sem `uv`? `pip install -e ".[dev]"` também funciona.

## Pull requests

1. **Abra uma issue primeiro** para mudanças não triviais (mais de 20 linhas ou novo comportamento), para evitar PRs de surpresa.
2. **Crie o branch a partir de `main`**: `git checkout -b feat/your-feature`.
3. **Escreva testes** para o novo comportamento (usamos TDD; não reduza a cobertura).
4. **Execute as verificações obrigatórias localmente** antes de enviar (veja a lista de verificação).
5. **[Conventional Commits](https://www.conventionalcommits.org/)**: `feat:` · `fix:` · `docs:` · `refactor:` · `chore:` · `test:`.

### Lista de verificação do PR

- [ ] `uv run pytest` — tudo verde
- [ ] `uv run pre-commit run --all-files` — limpo
- [ ] `bash scripts/validate-refs.sh` — sem novos links quebrados (execute com acesso à rede)
- [ ] Tocou em algo em `claude_bootstrap/templates/`? `uv build && python3
      scripts/verify-wheel-tracked.py` — o build lê o sistema de arquivos, não o git, então
      um arquivo remanescente não rastreado pelo Git ali seria publicado sem atribuição
- [ ] `CHANGELOG.md` atualizado em `[Unreleased]`
- [ ] Documentação atualizada se o comportamento mudou
- [ ] Mensagem de commit no padrão Conventional Commit

## Guia de estilo

| Área | Regra |
|---|---|
| Python | `ruff` + `ruff-format`, `line-length = 110`, alvo `py311` (o pre-commit impõe) |
| Shell | sem avisos do `shellcheck`; nada de `set +e` sem justificativa |
| Markdown | GFM / compatível com Typora; somente tabelas com pipe, **sem ASCII de desenho de caixas**; callouts do GitHub (`> [!NOTE]`) |
| Identificadores | Inglês (`def install_profile`, não `def instala_perfil`) |
| Prosa | Inglês por padrão; PT-BR permitido para contexto específico do projeto |
| Referências | toda afirmação externa tem uma URL verificável — `scripts/validate-refs.sh` deve passar |
| `CLAUDE.md` | ≤60 linhas quando possível, no máximo ~140-150 — divida em `.claude/rules/<scope>*.md` se crescer |

## Adicionar um perfil

Guia completo: [`docs/05-profiles.md`](../05-profiles.md) §7. Em resumo:

1. Crie `claude_bootstrap/templates/profiles/<name>/profile.yaml` (`name`, `description`, `version` obrigatórios; `skills`/`rules`/`settings_overrides` opcionais).
2. Inclua skills em `skills/` com um `NOTICE.md` (procedência por skill) se for redistribuir.
3. Registre a heurística de detecção em `claude_bootstrap/detect.py` (`infer_profile`) e o nome em `interview.py` (`PROFILES`).
4. Adicione um `test_init_with_<name>_profile` espelhando os existentes em `tests/test_install.py`.

## Adicionar uma skill

Guia completo: [`docs/04-skills-curated.md`](../04-skills-curated.md) §7.

1. Adicione a entrada em `claude_bootstrap/registry/skills.yaml` (`name`, `description`, `source`, `tier`, `profiles`, `last_validated_at`).
2. Fonte `local` → adicione `SKILL.md` no perfil; fonte `github` → garanta que a URL + o caminho resolvam.
3. Valide: `uv run claude-bootstrap skill validate` + `bash scripts/validate-refs.sh`.
4. Se incluir a partir do upstream, fixe a versão e verifique o conteúdo com `scripts/verify-skill-provenance.py` e registre a procedência no `NOTICE.md` do perfil.

## Processo de release

Somente para mantenedores: veja [`RELEASE.md`](../../RELEASE.md).

## Código de Conduta e segurança

Ao participar, você concorda com o [Contributor Covenant](../../.github/CODE_OF_CONDUCT.md). Para relatos de segurança confidenciais, veja [`SECURITY.md`](../../.github/SECURITY.md).

## Dúvidas

[GitHub Discussions](https://github.com/ulissesflores/claude-bootstrap/discussions) para perguntas, ideias ou para mostrar o que você construiu.

A participação é regida pelo [Código de Conduta](../../.github/CODE_OF_CONDUCT.md).
