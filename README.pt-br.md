<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="claude-bootstrap" width="430">
</picture>

### Monta a configuração do Claude Code com um comando e a retira com outro.

O `claude-bootstrap` examina o seu projeto, mostra os sinais que encontrou e os arquivos que escreveria, e pergunta antes de escrever. Ele cria o `CLAUDE.md`, uma base de permissões em `.claude/settings.json`, as skills do perfil que você escolher e, em cinco dos seis perfis, regras por caminho.

![status](https://img.shields.io/badge/status-stable-3fb950?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21894809.svg)](https://doi.org/10.5281/zenodo.21894809)
[![PyPI](https://img.shields.io/pypi/v/claude-bootstrap?style=flat-square)](https://pypi.org/project/claude-bootstrap/)
![python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![license](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)
![tests](https://img.shields.io/badge/tests-321%20collected-3fb950?style=flat-square)
![skills](https://img.shields.io/badge/skills-25%20pinned%20%C2%B7%205%20first--party%20%C2%B7%201%20edited%20SKILL.md-7C5CFF?style=flat-square)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18539/badge)](https://www.bestpractices.dev/projects/18539)

[Por quê](#por-que-existe) · [Instalação](#instalação) · [Início rápido](#início-rápido) · [Perfis](#perfis) · [O que você recebe](#o-que-você-recebe) · [Documentação](docs/pt-br/) · [Contribuir](CONTRIBUTING.md) · [Página do projeto](https://ulissesflores.com/repositorios/claude-bootstrap)

<br/>

<img src="docs/assets/demo.gif" alt="claude-bootstrap init: detecção, plano, instalação, desinstalação" width="860">

🌐 [English](README.md) · **Português** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

## Por que existe

O Claude Code traz o próprio `/init`, que escreve um `CLAUDE.md`, e uma configuração interativa, ligada por `CLAUDE_CODE_NEW_INIT=1`, que também propõe skills e hooks. O `claude-bootstrap` **não os substitui**. Atende a outra necessidade: a mesma base, repetida em vários repositórios.

| | `/init` padrão | `claude-bootstrap` |
|---|---|---|
| **Escreve** | um `CLAUDE.md`, depois de explorar o seu código | `CLAUDE.md`, `PROJECT-STATE.md` e a árvore `.claude/` de um **perfil** |
| **Permissões** | não as escreve | as **permissões e bloqueios** padrão em `settings.json` |
| **Skills / regras** | não as instala | as skills do perfil, com o texto das licenças, e as regras dele |
| **Remoção** | à mão | `uninstall`, a partir de um manifesto com um hash por arquivo |

Use o `/init` para um `CLAUDE.md` tirado do seu código. Use o `claude-bootstrap` para uma base que você repete e pode remover. Mais em [`docs/pt-br/02-state-of-the-art.md`](docs/pt-br/02-state-of-the-art.md), seção 7.2.

## O que você recebe

- 🔎 **Mostra os sinais.** O `detect` imprime o que encontrou e o perfil que sugere: com `torch` no `pyproject.toml`, sugere `data-science`. Ele se guia por nomes de arquivos e palavras, então pode errar. No modo interativo, você escolhe o perfil, a menos que ele encontre dois ou mais; `--profile` o define direto.
- ✋ **Pergunta antes de escrever.** O `init` faz uma entrevista curta, mostra o plano e pergunta `[y/N]`; se você responder não, nada é escrito. `--yes` pula o plano e essa pergunta, não a entrevista. Em CI, use `--non-interactive`.
- 🧱 **Escreve os arquivos.** `CLAUDE.md` (meta: até 60 linhas), `PROJECT-STATE.md`, `settings.json`, as skills e as regras do perfil, e exemplos de `CLAUDE.md` para subpastas.
- ♻️ **Pode ser repetido e desfeito.** Rodar o `init` de novo mantém os arquivos que existem, a menos que você use `--force`, e só acrescenta ao `.gitignore` os padrões que faltam. Onde um arquivo difere, o `update` escreve a versão dele ao lado da sua, como `<arquivo>.new`, e mantém a proposta que você editou. O `uninstall` remove o que a instalação escreveu e **mantém os arquivos que você editou**. No `.gitignore`, tira só o próprio bloco; se você editou dentro do bloco, o bloco fica. O que é alcançado por link simbólico fica onde está.
- 📦 **Diz de onde veio cada skill.** Os perfis trazem 30 skills: 25 copiadas de três repositórios públicos, cada uma presa a um commit fixo, e 5 escritas aqui. Cada uma vem com o texto da licença, MIT ou Apache-2.0. O `scripts/verify-skill-provenance.py` compara o `SKILL.md` das 25 com o original: 16 são idênticos, 8 diferem só em espaços e 1 (`api-design-reviewer`) foi editado aqui, onde um UUID de exemplo virou um marcador para passar na varredura de segredos. Quatro scripts também foram editados aqui, como dizem os avisos dos perfis. Os outros arquivos de cada skill ficam fora dessa comparação, que o CI repete toda semana.
- 🧹 **Deixa o controle com você.** Configurações, instruções e regras são texto editável. Algumas skills também trazem scripts. `claude-bootstrap skill remove NOME` apaga uma skill.

## Instalação

**A versão 1.0.0, a que está no PyPI, pode apagar o que você escreveu** ao atualizar ou desinstalar: linhas do `.gitignore`, arquivos idênticos aos modelos dela, e propostas `<arquivo>.new` ou skills que você editou. A `v1.0.0-rc1` tem o mesmo código. A correção está na `main`, ainda sem versão publicada. Se você instalou com uma delas, copie antes esses arquivos: o registro do que ela escreveu é incompleto, e uma versão mais nova não o conserta.

Instale a partir da `main`, que tem a correção descrita acima:

```bash
uv tool install git+https://github.com/ulissesflores/claude-bootstrap
# pipx install git+https://github.com/ulissesflores/claude-bootstrap
```

O pacote no PyPI é a versão **1.0.0**, publicada em 2026-08-11. `uv tool install claude-bootstrap`, `pipx install claude-bootstrap`, `pip install claude-bootstrap` e o [`install.sh`](install.sh) instalam essa versão, sem a correção. A `main` também informa `v1.0.0`, porque nenhuma versão mais nova foi publicada.

Requer **Python 3.11 ou posterior**.

## Início rápido

```bash
# 1. (opcional) ver os sinais deste projeto; não escreve nada
claude-bootstrap detect

# 2. entrevista, plano, confirmação, instalação
claude-bootstrap init --profile data-science

# 3. conferir a instalação (13 verificações)
claude-bootstrap doctor

# mudou de ideia? remove o que foi instalado, mantém o que você editou
claude-bootstrap uninstall
```

`claude-bootstrap init --check` mostra quais arquivos seriam criados e não escreve nada no projeto. O manifesto é o único arquivo que falta nessa lista.

## Perfis

Um repositório com uma só tecnologia recebe um perfil. Quando a detecção acha dois ou mais perfis num **monorepo**, o `init` instala a união deles; ela não percorre todas as pastas. Cada perfil que traz skills lista a origem de cada uma no seu `NOTICE.md`.

| Perfil | Skills | Origem |
|---|---|---|
| `universal-software` | 5 | escritas aqui, MIT |
| `academic` | 3 | `K-Dense-AI/scientific-agent-skills` (MIT) |
| `data-science` | 6 | `alirezarezvani/claude-skills` (MIT) |
| `frontend` | 7 | 3 `anthropics/skills` (Apache-2.0) + 4 `alirezarezvani/claude-skills` (MIT) |
| `devops` | 5 | `alirezarezvani/claude-skills` (MIT) |
| `backend` | 4 | `alirezarezvani/claude-skills` (MIT) |

O `detect` lê nomes de arquivos e dependências: `*.tex` indica academic, `torch` ou `tensorflow` indicam data-science, `package.json` com `tsconfig` indica frontend, um framework web indica backend, `*.tf` ou `Chart.yaml` indicam devops. Num monorepo com, por exemplo, `frontend/` e `backend/`, o `init` escreve um só `.claude/` na raiz, com as permissões, skills e regras dos dois, e um `CLAUDE.md` curto em cada uma dessas pastas. A detecção não combina o `academic` com outros perfis. Detalhes em [`docs/pt-br/05-profiles.md`](docs/pt-br/05-profiles.md).

<div align="center"><img src="docs/assets/detect.gif" alt="claude-bootstrap detect em quatro tipos de projeto" width="640"></div>

## O que é instalado

```text
seu-projeto/
├── CLAUDE.md                      # instruções do projeto
├── PROJECT-STATE.md               # estado do projeto, que você mantém em dia
├── .gitignore                     # as suas linhas, mais os padrões que faltam
└── .claude/
    ├── settings.json              # permissões e bloqueios
    ├── skills/<name>/             # skills do perfil
    ├── rules/<name>.md            # regras por caminho, quando o perfil as tem
    └── .bootstrap-manifest.json   # o que foi instalado, para o `uninstall`
```

Este é o núcleo. A instalação também escreve `.mcp.json.example`, exemplos de `CLAUDE.md` em subpastas e, em alguns perfis, agentes.

## Distribuição

Cada perfil também é um **plugin do Claude Code**, listado em [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json); assim, as skills dele podem ser instaladas com `/plugin install` e ativadas em `/plugin`.

## Documentação

Índice completo: [`docs/pt-br/`](docs/pt-br/).

| Você quer… | Leia |
|---|---|
| Entender a arquitetura e o fluxo | [`00-overview`](docs/pt-br/00-overview.md) · [`06-bootstrap-flow`](docs/pt-br/06-bootstrap-flow.md) |
| Comparar com a especificação do Claude Code | [`01-canonical-anthropic`](docs/pt-br/01-canonical-anthropic.md) · [`02-state-of-the-art`](docs/pt-br/02-state-of-the-art.md) |
| Evitar erros comuns | [`03-anti-patterns`](docs/pt-br/03-anti-patterns.md) |
| Trabalhar com skills e perfis | [`04-skills-curated`](docs/pt-br/04-skills-curated.md) · [`05-profiles`](docs/pt-br/05-profiles.md) |
| Procurar um termo ou resolver um problema | [`07-glossary`](docs/pt-br/07-glossary.md) · [`08-faq`](docs/pt-br/08-faq.md) |

## Contribuir

Issues e pull requests são bem-vindos. Rode `uv sync --extra dev` para preparar o ambiente, e `uv run python -m pytest` e `uv run pre-commit run --all-files` antes de enviar. Os commits seguem [Conventional Commits](https://www.conventionalcommits.org). Veja o [`CONTRIBUTING.md`](CONTRIBUTING.md) e o [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md).

## Licença

[MIT](LICENSE) © [Carlos Ulisses Flores](https://ulissesflores.com). As skills copiadas de outros repositórios mantêm as suas licenças, MIT ou Apache-2.0: veja o `NOTICE.md` de cada perfil e o `LICENSE.txt` em cada skill. As skills do `universal-software` são MIT. Funciona com o [`superpowers`](https://github.com/obra/superpowers) quando você o tem instalado. Nenhum perfil inclui as skills dele; o `claude-bootstrap skill add NAME` pode buscá-las lá.
