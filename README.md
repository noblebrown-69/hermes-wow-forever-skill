# WoW Forever expert: a standalone Hermes skill

A neutral, sourced question-answering skill for **World of Warcraft: Forever**, Blizzard's 2026 classic-era version of original World of Warcraft (client 1.60.1, addon interface 16001). It works on any [Hermes Agent](https://github.com/NousResearch/hermes-agent) bot or profile. It carries no persona and does not depend on any particular profile, plugin or add-on.

## What it does

- Ships a small knowledge base (about 20 KB of Markdown) under `skills/wow-forever-expert/references/`. Every fact names its source.
- Ships `scripts/kb_search.sh`, a POSIX `sh` search script with no dependencies beyond `grep`, `find` and `sed`. It locates `references/` relative to its own path, so it works wherever the skill is installed.
- Tells the agent to run that search **first** for any question about a location, quest, NPC, item or route.
- Falls back to cited web lookups (official Blizzard news and hotfix posts, Wowhead's WoW Forever pages, Wowhead Classic pages for shared content) when the knowledge base has no answer.
- Tells the agent never to invent coordinates or quest steps, and to say when something is unverified.

## Install

From GitHub, with the Hermes Skills Hub:

```bash
hermes skills install noblebrown-69/hermes-wow-forever-skill/skills/wow-forever-expert
```

Or add this repository as a tap, then install by name:

```bash
hermes skills tap add noblebrown-69/hermes-wow-forever-skill
hermes skills install noblebrown-69/hermes-wow-forever-skill/wow-forever-expert
```

Or copy the folder by hand into a profile's skills directory:

```bash
cp -r skills/wow-forever-expert ~/.hermes/skills/
```

Check that Hermes sees it:

```bash
hermes skills list | grep wow-forever-expert
```

When the skill loads, Hermes replaces `${HERMES_SKILL_DIR}` in `SKILL.md` with the skill's absolute directory, so the agent runs:

```bash
sh "${HERMES_SKILL_DIR}/scripts/kb_search.sh" "mankrik"
```

## Layout

```text
hermes-wow-forever-skill/
├── README.md
├── LICENSE
├── SUBMISSION.md
└── skills/
    └── wow-forever-expert/
        ├── SKILL.md
        ├── references/
        │   ├── README.md
        │   ├── forever-vs-classic.md
        │   ├── patch-notes.md
        │   ├── zones-and-travel.md
        │   ├── quests.md
        │   ├── quest-coordinates.md
        │   ├── dungeons.md
        │   ├── professions.md
        │   ├── vendors-and-trainers.md
        │   ├── warrior-guide.md
        │   └── sources.md
        └── scripts/
            ├── kb_search.sh
            └── refresh_live.py
```

The repository uses the `skills/<name>/SKILL.md` tap layout, so the skill folder installs on its own and the repository README and license stay outside it.

## Bundled knowledge

| File | Contents |
|---|---|
| `forever-vs-classic.md` | What WoW Forever is, launch dates, new race and zones, rulesets (Normal, PvP, Roleplay-PvP, Roleplay; Hardcore from February 4, 2027), Legacy System, camping |
| `patch-notes.md` | Current client version and build, dated hotfixes and raid launch |
| `zones-and-travel.md` | Zones by level and faction, Alliance boats and the Deeprun Tram, an Alliance route example |
| `quests.md` | Notable quest chains and pitfalls |
| `quest-coordinates.md` | Quest giver and objective coordinates checked against Wowhead Classic NPC pages |
| `dungeons.md` | Dungeons by level, the nine new Forever dungeons, raids |
| `professions.md` | Profession ranks, camp objects, Merchant's Favor |
| `vendors-and-trainers.md` | Alliance weapon masters, class trainers, riding |
| `warrior-guide.md` | Warrior milestones, specs, changes from Classic |
| `sources.md` | Every source URL, with fetch date |

The snapshot is dated 2026-12-28.

## Optional refresh

The skill schedules nothing. `scripts/refresh_live.py` (Python 3 standard library only) downloads the Blizzard World of Warcraft news page and the Wowhead WoW Forever news page, saves their headlines under `references/live/`, and `kb_search.sh` searches that folder when it exists. Run it by hand when you want newer headlines:

```bash
python3 ~/.hermes/skills/wow-forever-expert/scripts/refresh_live.py
```

It identifies itself, waits between requests, and keeps the previous snapshot if a page cannot be fetched. Updating or reinstalling the skill may remove `references/live/`.

## Data sources

Official Blizzard news and hotfix posts, Wowhead (WoW Forever news and Classic NPC pages), and community references (Wikipedia, classicwowforever.com, foreverdb.net) where marked. See `skills/wow-forever-expert/references/sources.md`.

## Disclaimer

This is an unofficial community project. It is not affiliated with, endorsed by, or sponsored by Blizzard Entertainment. World of Warcraft and Blizzard Entertainment are trademarks or registered trademarks of Blizzard Entertainment, Inc. Game facts can change with patches; check the cited sources for current information.

## License

MIT. See [LICENSE](LICENSE).
