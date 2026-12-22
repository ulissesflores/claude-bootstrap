"""No command prints a secret value: it prints names, paths, counts and placeholders.

CodeQL flags `print(...)` of anything whose name contains "secret", "private" and similar
(`py/clear-text-logging-sensitive-data`). For each flagged program this test feeds it a
canary that looks like a secret value, runs it, and checks that the canary never comes back.
A program that echoed its input would fail here, so the test is the evidence that those
alerts describe names, paths and placeholders, not secret values.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILES = REPO_ROOT / "claude_bootstrap" / "templates" / "profiles"
VAULT = PROFILES / "devops/skills/secrets-vault-manager/scripts"
ROLLBACK = PROFILES / "backend/skills/migration-architect"
# Split so this file does not trip the privacy guard it lives next to; the values are decoys, not people.
REAL_EMAIL = "real.person" + "@" + "example.org"
REAL_PHONE = "+55 11 9" + "0000-0000"
CANARIES = ("CANARY-VALUE-111", "CANARY-PW-222", "CANARY-DBPASS-333", "CANARY-ENV-444", "CANARY-HOOK-555")


def _run(args: list[str], ok: tuple[int, ...] = (0,)) -> str:
    done = subprocess.run(
        [sys.executable, "-I", *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
        cwd=REPO_ROOT,
    )
    assert done.returncode in ok, done.stderr
    return done.stdout + done.stderr


def _assert_clean(text: str) -> None:
    assert text.strip(), "the program printed nothing, so the test proves nothing"
    for canary in CANARIES:
        assert canary not in text


def test_rotation_planner_prints_names_and_counts_only(tmp_path):
    inventory = tmp_path / "inventory.json"
    inventory.write_text(
        json.dumps(
            [
                {
                    "name": "prod-db-password",
                    "type": "database",
                    "store": "vault",
                    "last_rotated": "2026-01-15",
                    "owner": "platform-team",
                    "environment": "production",
                    "value": CANARIES[0],
                    "password": CANARIES[1],
                }
            ]
        )
    )
    for extra in ([], ["--json"]):
        out = _run([VAULT / "rotation_planner.py", "--inventory", inventory, "--policy", "30d", *extra])
        assert "prod-db-password" in out
        _assert_clean(out)


def test_vault_config_generator_prints_paths_and_commands_only():
    out = _run(
        [
            VAULT / "vault_config_generator.py",
            "--app-name",
            "payment-service",
            "--auth-method",
            "approle",
            "--secrets",
            "db-creds,api-key,tls-cert,encryption,config",
        ]
    )
    assert 'path "secret/data/production/payment-service/api-keys"' in out
    _assert_clean(out)


def test_rollback_generator_prints_placeholder_contacts_only(tmp_path):
    plan = json.loads((ROLLBACK / "assets/sample_database_migration.json").read_text())
    plan.update(
        {
            "password": CANARIES[1],
            "connection_string": f"postgres://u:{CANARIES[2]}@h/db",
            "owner_email": REAL_EMAIL,
            "phone": REAL_PHONE,
        }
    )
    plan_file = tmp_path / "plan.json"
    plan_file.write_text(json.dumps(plan))
    out = _run([ROLLBACK / "scripts/rollback_generator.py", "--input", plan_file, "--format", "both"])
    _assert_clean(out)
    assert REAL_EMAIL not in out and REAL_PHONE not in out
    assert "+1-XXX-XXX-XXXX" in out  # the contact table is a template with placeholders


def test_doctor_and_audit_print_rule_names_not_file_contents(tmp_path):
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"API_KEY": CANARIES[3]},
                "permissions": {"allow": ["Bash(ls)"], "deny": ["Read(./.env)", "Read(./secrets/**)"]},
                "hooks": {
                    "PreToolUse": [
                        {"matcher": "Bash", "hooks": [{"type": "command", "command": f"echo {CANARIES[4]}"}]}
                    ]
                },
            }
        )
    )
    (tmp_path / ".env").write_text(f"TOKEN={CANARIES[0]}\n")
    for command in ("doctor", "audit"):
        for extra in ([], ["--json"]):
            out = _run(
                [
                    "-c",
                    "import sys; sys.path.insert(0, sys.argv.pop(1)); from claude_bootstrap import cli; "
                    "sys.exit(cli.main())",
                    REPO_ROOT,
                    command,
                    tmp_path,
                    *extra,
                ],
                ok=(0, 1),
            )
            _assert_clean(out)
