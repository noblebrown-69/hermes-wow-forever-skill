# Nous Hermes Marketplace submission plan (draft, not submitted)

Status: draft only. No pull request, issue, or fork has been opened at NousResearch/hermes-agent.
Before any PR is opened, Ultron sandbox-tests the commit on a bot with no Jaina profile, and the owner approves the submission.

## How a skill reaches the Marketplace

The Hermes Marketplace and the CLI read `hermes-assets.nousresearch.com/api/skills-index.json`
(mirrored from `/docs/api/skills-index.json`). `.github/workflows/skills-index.yml` rebuilds it
twice daily (06:00 and 18:00 UTC) with `scripts/build_skills_index.py`, and `deploy-site.yml` publishes it.

`build_skills_index.py` crawls fixed sources: official optional skills, GitHub taps, well-known endpoints,
browse.sh and LobeHub. The GitHub part comes only from `GitHubSource.DEFAULT_TAPS` in
`tools/skills_hub_github.py`. There is no skills catalog file, and `scripts/validate_plugin_catalog.py`
validates only `plugin-catalog/*.yaml`, so it does not apply to skills.

A community skill repo is therefore listed by a PR that adds the repo to `DEFAULT_TAPS`.
Until then the skill is still installable directly:

    hermes skills install noblebrown-69/hermes-wow-forever-skill/skills/wow-forever-expert
    hermes skills tap add noblebrown-69/hermes-wow-forever-skill

## Files the PR edits

1. `tools/skills_hub_github.py`: one entry in `GitHubSource.DEFAULT_TAPS`:

       # noblebrown-69/hermes-wow-forever-skill: one skill, skills/wow-forever-expert/, MIT.
       # Community trust on purpose (not in tools/skills_guard.py::TRUSTED_REPOS).
       {"repo": "noblebrown-69/hermes-wow-forever-skill", "path": "skills/"},

2. `apps/docs/content/en/user-guide/features/skills.md`: one bullet in the "Default taps (browsable without any setup)" list:

       - [noblebrown-69/hermes-wow-forever-skill](https://github.com/noblebrown-69/hermes-wow-forever-skill) - WoW Forever reference skill with a bundled knowledge base

Not changed: `tools/skills_guard.py` `TRUSTED_REPOS` (the tap stays community trust, like the science taps),
and the provider label maps (optional; a label needs a matching Marketplace filter entry).

Required fields of a tap entry: `repo` (`owner/repo`) and `path` (folder holding the skill directories; `skills/` here).
Optional: `bucket` (shared category label).

## Validation of skill commit d667873c95c061ca474d4fdae503cd410bbf62d7 (2026-12-29)

- `dash -n skills/wow-forever-expert/scripts/kb_search.sh`: ok; `refresh_live.py` parses.
- `kb_search.sh "deadmines"`: returns the Moonbrook Defias mine entrance at Westfall 42.4, 70.4 and the Alliance route.
- Both Hermes frontmatter parsers read the same metadata, including the `wow forever` and `classic` tags.
- Installed from GitHub into a throwaway Hermes home with `hermes skills install noblebrown-69/hermes-wow-forever-skill/skills/wow-forever-expert`:
  scan SAFE, ALLOWED; all 14 files identical to that commit; `source_revision` is that commit.
  The installed search script returned the Deadmines entrance. The throwaway home was deleted afterwards.
- `scan_skill(..., source="community")`: safe, 0 findings.
- `GitHubSource.search()` restricted to this tap: "wow forever", "WOW FOREVER" and "classic" each returned
  `wow-forever-expert` with community trust; an unrelated query returned nothing.
- Direct installation from the raw SKILL.md URL was also SAFE, but that path installed 13 files and
  omitted `scripts/kb_search.sh`. Use the repository identifier above.

The previous sandbox review of `7286dbd` on a bot with no Jaina profile passed.

## Local dry run (throwaway clone of NousResearch/hermes-agent main a00791a9, 2026-12-28)

- Both edits applied locally only; `python -c "import ast; ast.parse(...)"` on the edited module: ok.
- `GitHubSource._list_skills_in_repo("noblebrown-69/hermes-wow-forever-skill", "skills/")`:
  `listed: noblebrown-69/hermes-wow-forever-skill/skills/wow-forever-expert | name: wow-forever-expert | trust: community`
- Repo in `TRUSTED_REPOS`: False.
- Fetch of the bundle returned all 14 files (SKILL.md, 11 references, 2 scripts). Warning: optional `references/live` is absent until the refresh script runs.
- `scan_skill(..., source="community")`: verdict safe, 0 findings.
- `bash scripts/run_tests.sh tests/tools/test_skills_hub.py`: 109 passed, 0 failed, 1 skipped.
- `python scripts/validate_plugin_catalog.py plugin-catalog/`: OK, 3483 files valid (plugin catalog only; run for completeness).
- `GitHubSource.search("wow forever")` did not finish within 120 s unauthenticated (it crawls every default tap through the GitHub API), so it was not used as a check.

## Draft PR title

feat(skills-hub): add noblebrown-69/hermes-wow-forever-skill as a community default tap

## Draft PR body

## Summary

[`noblebrown-69/hermes-wow-forever-skill`](https://github.com/noblebrown-69/hermes-wow-forever-skill) (MIT, one skill) becomes a default GitHub tap, browsable and searchable without setup.

`wow-forever-expert` answers World of Warcraft: Forever questions (quests, NPCs, zones, routes, dungeons, professions, patch notes) from a small sourced knowledge base bundled inside the skill under `references/`. A dependency-free POSIX `sh` search script under `scripts/` resolves `references/` relative to its own directory, so the skill works on any Hermes bot or profile. When the knowledge base has no answer, the skill directs the agent to cited web lookups on official Blizzard news and hotfix pages and Wowhead.

## Changes

- `tools/skills_hub_github.py`: `{"repo": "noblebrown-69/hermes-wow-forever-skill", "path": "skills/"}` added to `GitHubSource.DEFAULT_TAPS`.
- `apps/docs/content/en/user-guide/features/skills.md`: listed under "Default taps (browsable without any setup)".

Not touching `tools/skills_guard.py`. This stays `community` trust, like the science-bucket taps.

## Compatibility

The repo uses the flat `skills/<name>/SKILL.md` tap layout. The skill folder is self-contained (`SKILL.md`, `references/`, `scripts/`), with no symlinks, so single-skill installs work.

## Validation

- `_list_skills_in_repo("noblebrown-69/hermes-wow-forever-skill", "skills/")` lists `wow-forever-expert` with community trust.
- `scan_skill(..., source="community")`: safe, 0 findings.
- `tests/tools/test_skills_hub.py`: 109 passed, 1 skipped.
- Skill commit `d667873`: installed from the GitHub identifier into a clean Hermes home: scan SAFE, ALLOWED; all 14 files identical; the installed search script returned the Deadmines entrance. The throwaway home was deleted afterwards.
- Skill commit `d667873`: `GitHubSource.search("wow forever")`, restricted to this tap, returned `wow-forever-expert` with community trust.
- Earlier version: installed from the GitHub identifier into a clean Hermes home: scan SAFE, ALLOWED; listed as enabled; the bundled search script ran from the installed location.
