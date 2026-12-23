"""Nothing the user wrote is lost: uninstall takes back only what install put there."""

import hashlib
import json
import subprocess
from pathlib import Path

import pytest
from conftest import REPO_ROOT, run_python
from test_install import VARS_UNIVERSAL

BASE = REPO_ROOT / "claude_bootstrap" / "templates" / "_base"
TEMPLATE = (BASE / ".gitignore").read_text()
MANIFEST = ".claude/.bootstrap-manifest.json"


def _install(target: Path, *flags: str, **changes: str) -> dict:
    vars_json = json.dumps({**json.loads(VARS_UNIVERSAL), **changes})
    rc, out, err = run_python("install.py", ["--vars-json", vars_json, "--target", str(target), *flags])
    assert rc == 0, err
    return {a["file"]: a["status"] for a in json.loads(out)["actions"]}


def _uninstall(target: Path) -> dict:
    rc, out, err = run_python("uninstall.py", ["--target", str(target)])
    assert rc == 0, err
    return json.loads(out)


@pytest.mark.parametrize("eol", ["\n", "\r\n"])
def test_gitignore_keeps_lines_before_after_and_equal_to_ours(tmp_project: Path, eol: str):
    """User lines above, below and identical to managed ones all survive, byte for byte."""
    gi = tmp_project / ".gitignore"
    before = eol.join(["# mine", "node_modules/", "before/", ""]).encode()
    after = eol.join(["", "# also mine", "after/", ".env", "node_modules/", ""]).encode()
    gi.write_bytes(before)
    _install(tmp_project)
    gi.write_bytes(gi.read_bytes() + after)
    _uninstall(tmp_project)
    assert gi.read_bytes() == before + after


def test_gitignore_created_by_us_keeps_lines_added_later(tmp_project: Path):
    _install(tmp_project)
    gi = tmp_project / ".gitignore"
    gi.write_text("first/\n" + gi.read_text() + "last/\n.env\n")
    _uninstall(tmp_project)
    assert gi.read_text() == "first/\nlast/\n.env\n"


@pytest.mark.parametrize("content", [TEMPLATE, "node_modules/\n.env\n", ""])
def test_preexisting_gitignore_is_never_deleted(tmp_project: Path, content: str):
    """Even when every line of it is also one of ours, or it is empty."""
    gi = tmp_project / ".gitignore"
    gi.write_text(content)
    _install(tmp_project)
    _uninstall(tmp_project)
    assert gi.exists() and gi.read_text() == content


def test_gitignore_block_edited_by_the_user_is_kept(tmp_project: Path):
    """In doubt about whose line it is, it stays, and the report says so."""
    gi = tmp_project / ".gitignore"
    gi.write_text("before/\n")
    _install(tmp_project)
    edited = gi.read_text().replace(".idea/\n", ".idea/\nmine-inside/\n")
    gi.write_text(edited)
    assert _uninstall(tmp_project)["gitignore"].startswith("modified-kept")
    assert gi.read_text() == edited


def test_gitignore_edit_glued_to_the_first_line_is_kept(tmp_project: Path):
    _install(tmp_project)
    gi = tmp_project / ".gitignore"
    gi.write_text("local" + gi.read_text())
    kept = gi.read_text()
    _uninstall(tmp_project)
    assert gi.read_text() == kept


def test_gitignore_with_a_second_copy_of_the_block_is_kept(tmp_project: Path):
    """Nothing says which copy is ours, and a `!pattern` between them can change the meaning."""
    gi = tmp_project / ".gitignore"
    gi.write_text("before/\n")
    _install(tmp_project)
    gi.write_text(gi.read_text() + "!*.log\n" + gi.read_text().removeprefix("before/\n"))
    kept = gi.read_text()
    _uninstall(tmp_project)
    assert gi.read_text() == kept


def test_gitignore_pattern_with_leading_space_is_another_pattern(tmp_project: Path):
    gi = tmp_project / ".gitignore"
    gi.write_text(" .env\n")
    _install(tmp_project)
    assert ".env" in gi.read_text().splitlines()


def test_a_linked_gitignore_is_kept(tmp_path: Path):
    project, shared = tmp_path / "project", tmp_path / "shared"
    project.mkdir()
    (project / ".gitignore").write_text("before/\n")
    _install(project)
    (project / ".gitignore").rename(shared)
    (project / ".gitignore").symlink_to(shared)
    kept = shared.read_text()
    _uninstall(project)
    assert shared.read_text() == kept


def test_a_manifest_cannot_reach_outside_the_project(tmp_path: Path):
    project, outside = tmp_path / "project", tmp_path / "outside.md"
    project.mkdir()
    outside.write_text("not yours\n")
    _install(project)
    manifest = json.loads((project / MANIFEST).read_text())
    sha = hashlib.sha256(outside.read_bytes()).hexdigest()
    manifest["files"] += [{"path": p, "sha256": sha} for p in ("../outside.md", str(outside))]
    (project / MANIFEST).write_text(json.dumps(manifest))
    _uninstall(project)
    assert outside.exists()


def test_gitignore_merged_twice_is_fully_reverted(tmp_project: Path):
    """The user drops their own `.env`, a second install adds it: both blocks come out."""
    gi = tmp_project / ".gitignore"
    gi.write_text(".env\nbefore/\n")
    _install(tmp_project)
    _install(tmp_project)  # nothing to add: the record of the first block must survive
    gi.write_text(gi.read_text().replace(".env\n", "", 1))
    _install(tmp_project)
    blocks = json.loads((tmp_project / MANIFEST).read_text())["gitignore_blocks"]
    assert len(blocks) == 2 and all(block in gi.read_text() for block in blocks)
    gi.write_text(gi.read_text() + "after/\n")
    _uninstall(tmp_project)
    assert gi.read_text() == "before/\nafter/\n"


def test_gitignore_block_deleted_by_the_user_is_forgotten(tmp_project: Path):
    """A reinstall leaves one record for one block, so a second copy is not ours to take."""
    gi = tmp_project / ".gitignore"
    gi.write_text("before/\n")
    _install(tmp_project)
    gi.write_text("before/\n")
    _install(tmp_project)
    assert len(json.loads((tmp_project / MANIFEST).read_text())["gitignore_blocks"]) == 1


def test_gitignore_without_final_newline_keeps_two_lines_apart(tmp_project: Path):
    gi = tmp_project / ".gitignore"
    gi.write_text("user/")
    _install(tmp_project)
    gi.write_text(gi.read_text() + "after/\n")
    _uninstall(tmp_project)
    assert gi.read_text() == "user/\nafter/\n"


def test_gitignore_of_a_1_0_0_install_is_left_alone(tmp_project: Path):
    """The 1.0.0 manifest does not say which lines install wrote: in doubt, all stay."""
    gi = tmp_project / ".gitignore"
    gi.write_text("node_modules/\nbefore/\n")
    _install(tmp_project)
    manifest = json.loads((tmp_project / MANIFEST).read_text())
    del manifest["gitignore_blocks"], manifest["gitignore_created"]
    (tmp_project / MANIFEST).write_text(json.dumps(manifest))
    gi.write_text(gi.read_text() + "after/\n")
    kept = gi.read_text()
    assert _uninstall(tmp_project)["gitignore"].startswith("kept")
    assert gi.read_text() == kept


def test_preexisting_file_identical_to_a_template_is_kept(tmp_project: Path):
    """A file that was there before install is the user's, even if the bytes are the same."""
    mcp = tmp_project / ".mcp.json.example"
    mcp.write_bytes((BASE / ".mcp.json.example").read_bytes())
    _install(tmp_project)
    _install(tmp_project)
    _uninstall(tmp_project)
    assert mcp.read_bytes() == (BASE / ".mcp.json.example").read_bytes()


def test_an_edit_that_matches_the_next_install_is_still_an_edit(tmp_project: Path):
    _install(tmp_project)
    claude = tmp_project / "CLAUDE.md"
    old_name = json.loads(VARS_UNIVERSAL)["project_name"]
    claude.write_text(claude.read_text().replace(old_name, "renamed"))
    edited = claude.read_text()
    assert _install(tmp_project, project_name="renamed")["CLAUDE.md"] == "unchanged"
    _uninstall(tmp_project)
    assert claude.read_text() == edited


def test_links_made_by_the_user_are_not_followed(tmp_path: Path):
    """A linked file or folder is the user's, even when what it points to matches our bytes."""
    project, elsewhere = tmp_path / "project", tmp_path / "elsewhere"
    project.mkdir()
    _install(project)
    (project / ".claude" / "skills").rename(elsewhere)
    (project / ".claude" / "skills").symlink_to(elsewhere)
    copy = tmp_path / "copy.md"
    (project / "CLAUDE.md").rename(copy)
    (project / "CLAUDE.md").symlink_to(copy)
    before = sorted(elsewhere.rglob("*"))
    _uninstall(project)
    assert before and sorted(elsewhere.rglob("*")) == before
    assert (project / "CLAUDE.md").is_symlink() and copy.exists()


def test_update_never_overwrites_an_edited_new_file(tmp_project: Path):
    _install(tmp_project)
    _install(tmp_project, "--update", project_name="second")
    new = tmp_project / "CLAUDE.md.new"
    new.write_text(new.read_text() + "my merge notes\n")
    assert _install(tmp_project, "--update", "--check", project_name="third")["CLAUDE.md"] == "would-keep-new"
    statuses = _install(tmp_project, "--update", project_name="third")
    assert "my merge notes" in new.read_text()
    assert statuses["CLAUDE.md"] == "diverged (.new kept)"
    _uninstall(tmp_project)
    assert "my merge notes" in new.read_text()


def test_update_refreshes_its_own_untouched_new_file(tmp_project: Path):
    _install(tmp_project)
    _install(tmp_project, "--update", project_name="second")
    _install(tmp_project, "--update", project_name="third")
    assert "third" in (tmp_project / "CLAUDE.md.new").read_text()


def test_settings_with_user_edits_survive(tmp_project: Path):
    """settings.json carries the hooks and permissions; an edited one is not ours to delete."""
    _install(tmp_project)
    settings = tmp_project / ".claude" / "settings.json"
    data = json.loads(settings.read_text())
    data["hooks"] = {"Stop": []}
    settings.write_text(json.dumps(data))
    _install(tmp_project)
    _uninstall(tmp_project)
    assert json.loads(settings.read_text())["hooks"] == {"Stop": []}
    assert not (tmp_project / MANIFEST).exists()


def _skill(registry: Path, *args: str) -> tuple[int, str]:
    rc, out, err = run_python("skill.py", ["--registry", str(registry), *args])
    return rc, out + err


@pytest.fixture
def git_skill(tmp_path: Path) -> tuple[Path, Path, Path]:
    """A registry with one skill served from a local git repository, installed in a project."""
    src, target, registry = tmp_path / "upstream", tmp_path / "project", tmp_path / "registry.yaml"
    (src / "demo").mkdir(parents=True)
    (src / "demo" / "SKILL.md").write_text("upstream\n")
    git = ["git", "-C", str(src), "-c", "user.name=t", "-c", "user.email=nobody"]
    for cmd in (["init", "-q"], ["add", "."], ["-c", "commit.gpgsign=false", "commit", "-qm", "x"]):
        subprocess.run([*git, "-c", "core.hooksPath=/dev/null", *cmd], check=True)
    registry.write_text(
        "- name: demo\n  description: d\n  tier: 1\n  profiles: [universal-software]\n"
        f"  source: {{type: github, url: 'file://{src}', path: demo}}\n"
        "  last_validated_at: 2026-01-01\n"
    )
    target.mkdir()
    rc, out = _skill(registry, "add", "demo", "--target", str(target))
    assert rc == 0, out
    return registry, target, target / ".claude" / "skills" / "demo"


def test_skill_update_sets_aside_an_edited_skill(git_skill):
    """`skill update` reinstalls from source; the edited copy is moved, not destroyed."""
    registry, target, installed = git_skill
    backups = target / ".claude" / "skill-backups"
    _skill(registry, "update", "--target", str(target))
    assert not backups.exists(), "an untouched copy needs no backup"
    for text in ("edit one\n", "edit two\n"):
        (installed / "SKILL.md").write_text(text)
        rc, out = _skill(registry, "update", "--target", str(target))
        assert rc == 0, out
        assert (installed / "SKILL.md").read_text() == "upstream\n"
    assert [(backups / f"demo-{n}" / "SKILL.md").read_text() for n in (1, 2)] == ["edit one\n", "edit two\n"]


@pytest.mark.parametrize("kind", ["link", "dangling", "folder", "mode"])
def test_skill_update_sees_more_than_file_contents(git_skill, kind: str):
    registry, target, installed = git_skill
    if kind == "folder":
        (installed / "notes").mkdir()
    elif kind == "mode":
        (installed / "SKILL.md").chmod(0o755)
    else:
        (installed / "notes").symlink_to("SKILL.md" if kind == "link" else "nowhere")
    rc, out = _skill(registry, "update", "--target", str(target))
    assert rc == 0, out
    backup = target / ".claude" / "skill-backups" / "demo-1"
    if kind == "folder":
        assert (backup / "notes").is_dir()
    elif kind == "mode":
        assert (backup / "SKILL.md").stat().st_mode & 0o777 == 0o755
    else:
        assert str((backup / "notes").readlink()) == ("SKILL.md" if kind == "link" else "nowhere")


def test_forcing_a_linked_skill_keeps_what_the_link_points_to(tmp_path: Path):
    from claude_bootstrap import skill as mod

    source, mine = tmp_path / "source", tmp_path / "mine"
    for folder in (source, mine):
        folder.mkdir()
        (folder / "SKILL.md").write_text("same\n")
    installed = tmp_path / ".claude" / "skills" / "demo"
    installed.parent.mkdir(parents=True)
    installed.symlink_to(mine)
    skill = {"name": "demo", "source": {"path": str(source)}}
    assert mod.install_local(skill, tmp_path, force=True) == "installed"
    assert (mine / "SKILL.md").read_text() == "same\n"
    assert not installed.is_symlink()


def test_a_skill_never_deletes_its_own_source(tmp_path: Path):
    from claude_bootstrap import skill as mod

    installed = tmp_path / ".claude" / "skills" / "demo"
    installed.mkdir(parents=True)
    (installed / "SKILL.md").write_text("mine\n")
    entry = {"name": "demo", "source": {"type": "local", "path": str(installed)}}
    assert mod.install_local(entry, tmp_path, force=True).startswith("source-overlaps")
    assert (installed / "SKILL.md").read_text() == "mine\n"


@pytest.mark.parametrize("name", [".", "..", "demo/..", "../skills"])
def test_skill_remove_takes_one_skill_name_only(git_skill, name: str):
    registry, target, installed = git_skill
    rc, _ = _skill(registry, "remove", name, "--target", str(target))
    assert rc == 1 and (installed / "SKILL.md").exists()
