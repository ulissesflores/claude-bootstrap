<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="claude-bootstrap" width="430">
</picture>

### בונה את התצורה של Claude Code בפקודה אחת, ומסיר אותה בפקודה אחרת.

הכלי `claude-bootstrap` בוחן את הפרויקט, מציג את הסימנים שמצא ואת הקבצים שיכתוב, ושואל לפני הכתיבה. הוא יוצר `CLAUDE.md`, בסיס הרשאות ב-`.claude/settings.json`, את הסקילים של הפרופיל שנבחר, ובחמישה מתוך שישה פרופילים גם כללים לפי נתיב.

![status](https://img.shields.io/badge/status-stable-3fb950?style=flat-square)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21894809.svg)](https://doi.org/10.5281/zenodo.21894809)
[![PyPI](https://img.shields.io/pypi/v/claude-bootstrap?style=flat-square)](https://pypi.org/project/claude-bootstrap/)
![python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![license](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)
![tests](https://img.shields.io/badge/tests-321%20collected-3fb950?style=flat-square)
![skills](https://img.shields.io/badge/skills-25%20pinned%20%C2%B7%205%20first--party%20%C2%B7%201%20edited%20SKILL.md-7C5CFF?style=flat-square)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18539/badge)](https://www.bestpractices.dev/projects/18539)

[למה](#למה-זה-קיים) · [התקנה](#התקנה) · [התחלה מהירה](#התחלה-מהירה) · [פרופילים](#פרופילים) · [מה מקבלים](#מה-מקבלים) · [תיעוד](docs/) · [תרומה](CONTRIBUTING.md) · [דף הפרויקט](https://ulissesflores.com/he/repositorios/claude-bootstrap)

<br/>

<img src="docs/assets/demo.gif" alt="claude-bootstrap init: זיהוי, תוכנית, התקנה, הסרה" width="860">

🌐 [English](README.md) · [Português](README.pt-br.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

</div>

<div dir="rtl">

## למה זה קיים

ל-Claude Code יש פקודת `/init` משלו, שכותבת `CLAUDE.md`, וגם תצורה אינטראקטיבית, שמופעלת באמצעות `CLAUDE_CODE_NEW_INIT=1` ומציעה גם סקילים ו-hooks. הכלי `claude-bootstrap` **אינו מחליף אותן**. הוא עונה על צורך אחר: אותו בסיס, שחוזר על עצמו במאגרים רבים.

| | `/init` ברירת המחדל | `claude-bootstrap` |
|---|---|---|
| **כותב** | קובץ `CLAUDE.md`, אחרי סקירת הקוד | `CLAUDE.md`, `PROJECT-STATE.md` ועץ `.claude/` של **פרופיל** |
| **הרשאות** | לא כותב אותן | ברירות המחדל של **הרשאות וחסימות** ב-`settings.json` |
| **סקילים / כללים** | לא מתקין אותם | הסקילים של הפרופיל, עם נוסח הרישיונות, והכללים שלו |
| **הסרה** | ידנית | `uninstall`, לפי מניפסט עם גיבוב לכל קובץ |

השתמשו ב-`/init` כדי לקבל `CLAUDE.md` שנגזר מהקוד שלכם. השתמשו ב-`claude-bootstrap` כדי לקבל בסיס שאפשר לחזור עליו ולהסיר אותו. עוד ב-[`docs/02-state-of-the-art.md`](docs/02-state-of-the-art.md), סעיף 7.2 (באנגלית).

## מה מקבלים

- 🔎 **מציג את הסימנים.** הפקודה `detect` מדפיסה מה נמצא ואיזה פרופיל היא מציעה: אם `torch` מופיע ב-`pyproject.toml`, היא מציעה `data-science`. היא מסתמכת על שמות קבצים ומילים, ולכן עלולה לטעות. בהרצה אינטראקטיבית אתם בוחרים את הפרופיל, אלא אם נמצאו שניים או יותר; `--profile` קובע אותו ישירות.
- ✋ **שואל לפני הכתיבה.** הפקודה `init` מנהלת ריאיון קצר, מציגה את התוכנית ושואלת `[y/N]`; אם עונים לא, שום דבר לא נכתב. `--yes` מדלג על התוכנית ועל השאלה הזאת, אבל לא על הריאיון. ב-CI השתמשו ב-`--non-interactive`.
- 🧱 **כותב את הקבצים.** `CLAUDE.md` (יעד: עד 60 שורות), `PROJECT-STATE.md`, `settings.json`, הסקילים והכללים של הפרופיל, ודוגמאות `CLAUDE.md` לתיקיות משנה.
- ♻️ **אפשר לחזור עליו ולבטל אותו.** הרצה חוזרת של `init` שומרת את הקבצים הקיימים, אלא אם מוסיפים `--force`, ורק מוסיפה ל-`.gitignore` את התבניות החסרות. כשקובץ שונה, הפקודה `update` כותבת את הגרסה שלה לצד הגרסה שלכם, בשם `<file>.new`, ושומרת הצעה שערכתם. הפקודה `uninstall` מסירה את מה שההתקנה כתבה **ושומרת את הקבצים שערכתם**. ב-`.gitignore` היא מוציאה רק את הבלוק שלה; אם ערכתם בתוך הבלוק, הבלוק נשאר. מה שמגיעים אליו דרך קישור סימבולי נשאר במקומו.
- 📦 **אומר מאין בא כל סקיל.** בפרופילים יש 30 סקילים: 25 הועתקו משלושה מאגרים ציבוריים, כל אחד מקובע לקומיט מסוים, ו-5 נכתבו כאן. לכל אחד מצורף נוסח הרישיון, MIT או Apache-2.0. הסקריפט `scripts/verify-skill-provenance.py` משווה את קובץ `SKILL.md` של ה-25 למקור: 16 זהים, 8 שונים רק ברווחים, ו-1 (`api-design-reviewer`) נערך כאן, כשמזהה UUID לדוגמה הוחלף במציין מקום כדי לעבור את סריקת הסודות. גם ארבעה סקריפטים נערכו כאן, כמצוין בהודעות של הפרופילים. שאר הקבצים של כל סקיל אינם נכללים בהשוואה הזאת, שה-CI חוזר עליה בכל שבוע.
- 🧹 **משאיר את השליטה אצלכם.** ההגדרות, ההוראות והכללים הם טקסט שאפשר לערוך. חלק מהסקילים כוללים גם סקריפטים. הפקודה `claude-bootstrap skill remove NAME` מוחקת סקיל אחד.

## התקנה

**גרסה 1.0.0, זו שב-PyPI, עלולה למחוק דברים שכתבתם** בעת עדכון או הסרה: שורות ב-`.gitignore`, קבצים שזהים לתבניות שלה, והצעות `<file>.new` או סקילים שערכתם. בגרסה `v1.0.0-rc1` נמצא אותו קוד. התיקון נמצא ב-`main`, ועדיין לא פורסמה גרסה שכוללת אותו. אם התקנתם באחת מהן, העתיקו קודם את הקבצים האלה: הרישום שלה של מה שכתבה חלקי, וגרסה חדשה יותר אינה יכולה לתקן אותו.

התקינו מ-`main`, שכולל את התיקון שתואר למעלה:

```bash
uv tool install git+https://github.com/ulissesflores/claude-bootstrap
# pipx install git+https://github.com/ulissesflores/claude-bootstrap
```

החבילה ב-PyPI היא גרסה **1.0.0**, שפורסמה ב-2026-08-11. הפקודות `uv tool install claude-bootstrap`, `pipx install claude-bootstrap`, `pip install claude-bootstrap` והסקריפט [`install.sh`](install.sh) מתקינים את הגרסה הזאת, בלי התיקון. גם `main` מדווח `v1.0.0`, כי לא פורסמה גרסה חדשה יותר.

נדרש **Python 3.11 ומעלה**.

## התחלה מהירה

```bash
# 1. (לא חובה) לראות את הסימנים בפרויקט; לא כותב דבר
claude-bootstrap detect

# 2. ריאיון, תוכנית, אישור, התקנה
claude-bootstrap init --profile data-science

# 3. בדיקת ההתקנה (13 בדיקות)
claude-bootstrap doctor

# התחרטתם? מסיר את מה שהותקן, שומר את מה שערכתם
claude-bootstrap uninstall
```

`claude-bootstrap init --check` מציג אילו קבצים ייווצרו, ולא כותב דבר בפרויקט. המניפסט הוא הקובץ היחיד שחסר ברשימה.

## פרופילים

מאגר עם טכנולוגיה אחת מקבל פרופיל אחד. כשהזיהוי מוצא שני פרופילים או יותר ב**מונוריפו**, הפקודה `init` מתקינה את האיחוד שלהם; הזיהוי אינו סורק את כל התיקיות. כל פרופיל שכולל סקילים מפרט את המקור של כל אחד בקובץ `NOTICE.md` שלו.

| פרופיל | סקילים | מקור |
|---|---|---|
| `universal-software` | 5 | נכתבו כאן, MIT |
| `academic` | 3 | `K-Dense-AI/scientific-agent-skills` (MIT) |
| `data-science` | 6 | `alirezarezvani/claude-skills` (MIT) |
| `frontend` | 7 | 3 `anthropics/skills` (Apache-2.0) + 4 `alirezarezvani/claude-skills` (MIT) |
| `devops` | 5 | `alirezarezvani/claude-skills` (MIT) |
| `backend` | 4 | `alirezarezvani/claude-skills` (MIT) |

הפקודה `detect` קוראת שמות קבצים ותלויות: `*.tex` מצביע על academic, `torch` או `tensorflow` על data-science, `package.json` עם `tsconfig` על frontend, מסגרת ווב על backend, ו-`*.tf` או `Chart.yaml` על devops. במונוריפו עם `frontend/` ו-`backend/`, למשל, הפקודה `init` כותבת `.claude/` אחד בשורש, עם ההרשאות, הסקילים והכללים של שניהם, ו-`CLAUDE.md` קצר בכל אחת מהתיקיות האלה. הזיהוי אינו משלב את `academic` עם פרופילים אחרים. פרטים ב-[`docs/05-profiles.md`](docs/05-profiles.md) (באנגלית).

<div align="center"><img src="docs/assets/detect.gif" alt="claude-bootstrap detect על ארבעה סוגי פרויקטים" width="640"></div>

## מה מותקן

```text
your-project/
├── CLAUDE.md                      # הוראות הפרויקט
├── PROJECT-STATE.md               # מצב הפרויקט, שאתם מעדכנים
├── .gitignore                     # השורות שלכם, ועוד התבניות החסרות
└── .claude/
    ├── settings.json              # הרשאות וחסימות
    ├── skills/<name>/             # הסקילים של הפרופיל
    ├── rules/<name>.md            # כללים לפי נתיב, אם יש בפרופיל
    └── .bootstrap-manifest.json   # מה שהותקן, עבור `uninstall`
```

זהו הגרעין. ההתקנה כותבת גם `.mcp.json.example`, דוגמאות `CLAUDE.md` בתיקיות משנה, ובחלק מהפרופילים גם סוכנים.

## הפצה

כל פרופיל הוא גם **תוסף של Claude Code**, שרשום ב-[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), ולכן אפשר להתקין את הסקילים שלו עם `/plugin install` ולהפעיל אותם ב-`/plugin`.

## תיעוד

האינדקס המלא, באנגלית: [`docs/`](docs/).

| אתם רוצים… | קראו |
|---|---|
| להבין את הארכיטקטורה ואת התהליך | [`00-overview`](docs/00-overview.md) · [`06-bootstrap-flow`](docs/06-bootstrap-flow.md) |
| להשוות למפרט של Claude Code | [`01-canonical-anthropic`](docs/01-canonical-anthropic.md) · [`02-state-of-the-art`](docs/02-state-of-the-art.md) |
| להימנע מטעויות נפוצות | [`03-anti-patterns`](docs/03-anti-patterns.md) |
| לעבוד עם סקילים ופרופילים | [`04-skills-curated`](docs/04-skills-curated.md) · [`05-profiles`](docs/05-profiles.md) |
| לחפש מונח או לפתור בעיה | [`07-glossary`](docs/07-glossary.md) · [`08-faq`](docs/08-faq.md) |

## תרומה

אפשר לפתוח issues ו-pull requests. הריצו `uv sync --extra dev` כדי להכין את הסביבה, ואת `uv run python -m pytest` ו-`uv run pre-commit run --all-files` לפני השליחה. הקומיטים כתובים לפי [Conventional Commits](https://www.conventionalcommits.org). ראו את [`CONTRIBUTING.md`](CONTRIBUTING.md) ואת [`CODE_OF_CONDUCT.md`](.github/CODE_OF_CONDUCT.md).

## רישיון

[MIT](LICENSE) © [Carlos Ulisses Flores](https://ulissesflores.com). הסקילים שהועתקו ממאגרים אחרים שומרים על הרישיונות שלהם, MIT או Apache-2.0: ראו את `NOTICE.md` של כל פרופיל ואת `LICENSE.txt` של כל סקיל. הסקילים של `universal-software` הם ברישיון MIT. הכלי עובד עם [`superpowers`](https://github.com/obra/superpowers) אם הוא מותקן אצלכם. אף פרופיל אינו כולל את הסקילים שלו; `claude-bootstrap skill add NAME` יכולה להביא אותם משם.

</div>
