<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# תרומה ל-claude-bootstrap

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה שאתם כאן. בין אם אתם מתקנים שגיאת כתיב, אוצרים skill או מוסיפים פרופיל, תרומות מתקבלות בברכה, והמדריך הזה הופך את הדרך לברורה.

> [!NOTE]
> `v1.0.0`: המאגר ציבורי; קישורי ה-issue/PR שלהלן פעילים.

## דרכים לתרום

- 🐛 **דיווח על באג**: [תבנית דיווח על באג](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=bug_report.yml) (כללו את הפלט של `claude-bootstrap version` + `doctor`).
- 💡 **הצעת תכונה**: [בקשת תכונה](https://github.com/ulissesflores/claude-bootstrap/issues/new?template=feature_request.yml) **לפני** כתיבת קוד; תארו את *הבעיה*, לא רק את הפתרון.
- ✨ **משימות מתאימות למתחילים**: חפשו את התווית [`good first issue`](https://github.com/ulissesflores/claude-bootstrap/labels/good%20first%20issue).
- 📚 **שיפור התיעוד**: תיקונים ושיפורי בהירות תמיד מתקבלים בברכה.
- 🧩 **הוספת פרופיל או skill**: ראו את המדריכים המעשיים שלהלן.

## הגדרת סביבת פיתוח

נדרשים **Python 3.11+** ו-[`uv`](https://docs.astral.sh/uv/) (מומלץ).

```bash
git clone https://github.com/ulissesflores/claude-bootstrap
cd claude-bootstrap
uv sync --extra dev          # installs the package + jinja2/pyyaml/questionary/rich + pytest/pre-commit

uv run pytest                # the test suite (expect green)
uv run pre-commit run --all-files
uv run claude-bootstrap init --profile=universal-software --check   # dry-run the CLI
```

אין לכם `uv`? גם `pip install -e ".[dev]"` עובד.

## בקשות משיכה (Pull requests)

1. **פתחו issue קודם** לשינויים לא טריוויאליים (יותר מ-20 שורות או התנהגות חדשה), כדי להימנע מ-PR מפתיעים.
2. **צרו ענף חדש מ-`main`**: `git checkout -b feat/your-feature`.
3. **כתבו בדיקות** להתנהגות החדשה (אנו עובדים ב-TDD; אל תורידו את הכיסוי).
4. **הריצו את בדיקות החובה באופן מקומי** לפני הדחיפה (ראו את רשימת הבדיקה).
5. **[Conventional Commits](https://www.conventionalcommits.org/)**: ‏`feat:` · ‏`fix:` · ‏`docs:` · ‏`refactor:` · ‏`chore:` · ‏`test:`.

### רשימת בדיקה ל-PR

- [ ] `uv run pytest` — הכול ירוק
- [ ] `uv run pre-commit run --all-files` — נקי
- [ ] `bash scripts/validate-refs.sh` — אין קישורים שבורים חדשים (הריצו עם גישה לרשת)
- [ ] נגעתם במשהו תחת `claude_bootstrap/templates/`? ‏`uv build && python3
      scripts/verify-wheel-tracked.py` — הבנייה קוראת את מערכת הקבצים ולא את git, ולכן
      שריד שאינו במעקב שם היה מתפרסם ללא ייחוס
- [ ] `CHANGELOG.md` עודכן תחת `[Unreleased]`
- [ ] התיעוד עודכן אם ההתנהגות השתנתה
- [ ] הודעת commit בפורמט Conventional Commit

## מדריך סגנון

| תחום | כלל |
|---|---|
| Python | ‏`ruff` + ‏`ruff-format`, ‏`line-length = 110`, יעד `py311` (‏pre-commit אוכף) |
| Shell | נקי מאזהרות `shellcheck`; ללא `set +e` בלי הצדקה |
| Markdown | ‏GFM / ידידותי ל-Typora; טבלאות pipe בלבד, **ללא ASCII לציור תיבות**; ‏callouts של GitHub (‏`> [!NOTE]`) |
| מזהים | אנגלית (`def install_profile`, ולא `def instala_perfil`) |
| פרוזה | אנגלית כברירת מחדל; PT-BR מותר להקשר ייחודי לפרויקט |
| הפניות | לכל טענה חיצונית יש כתובת URL הניתנת לאימות — `scripts/validate-refs.sh` חייב לעבור |
| `CLAUDE.md` | ‏≤60 שורות כשאפשר, ~140-150 לכל היותר — פצלו ל-`.claude/rules/<scope>*.md` אם הוא גדל |

## הוספת פרופיל

מדריך מלא: [`docs/05-profiles.md`](../05-profiles.md) §7. בקצרה:

1. צרו את `claude_bootstrap/templates/profiles/<name>/profile.yaml` (‏`name`, ‏`description`, ‏`version` חובה; ‏`skills`/`rules`/`settings_overrides` אופציונליים).
2. צרפו skills תחת `skills/` יחד עם `NOTICE.md` (מקור לכל skill) אם מפיצים אותן מחדש.
3. רשמו את היוריסטיקת הזיהוי ב-`claude_bootstrap/detect.py` (‏`infer_profile`) ואת השם ב-`interview.py` (‏`PROFILES`).
4. הוסיפו `test_init_with_<name>_profile` בדומה לקיימים ב-`tests/test_install.py`.

## הוספת skill

מדריך מלא: [`docs/04-skills-curated.md`](../04-skills-curated.md) §7.

1. הוסיפו את הרשומה ל-`claude_bootstrap/registry/skills.yaml` (‏`name`, ‏`description`, ‏`source`, ‏`tier`, ‏`profiles`, ‏`last_validated_at`).
2. מקור `local` ← הוסיפו `SKILL.md` תחת הפרופיל; מקור `github` ← ודאו שה-URL והנתיב נפתרים.
3. אמתו: `uv run claude-bootstrap skill validate` + ‏`bash scripts/validate-refs.sh`.
4. אם מצרפים מ-upstream, נעלו גרסה ואמתו את התוכן באמצעות `scripts/verify-skill-provenance.py` ורשמו את המקור ב-`NOTICE.md` של הפרופיל.

## תהליך release

למתחזקים בלבד: ראו [`RELEASE.md`](../../RELEASE.md).

## קוד התנהגות ואבטחה

בהשתתפותכם אתם מסכימים ל-[Contributor Covenant](../../.github/CODE_OF_CONDUCT.md). לדיווחי אבטחה חסויים, ראו [`SECURITY.md`](../../.github/SECURITY.md).

## שאלות

[GitHub Discussions](https://github.com/ulissesflores/claude-bootstrap/discussions) לשאלות, לרעיונות או להצגת מה שבניתם.

ההשתתפות כפופה ל[קוד ההתנהגות](../../.github/CODE_OF_CONDUCT.md).
