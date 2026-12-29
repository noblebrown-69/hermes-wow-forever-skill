---
name: wow-forever-expert
description: Answer WoW Forever (World of Warcraft Forever) questions (quests, NPCs, zones, routes, dungeons, classes, professions, patch notes) from a bundled, sourced knowledge base, searched first, with cited web lookups for anything missing.
version: 1.0.1
author: noblebrown-69
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gaming, world-of-warcraft, wow-forever, "wow forever", classic, reference, knowledge-base]
---

# WoW Forever expert

World of Warcraft: Forever is Blizzard's 2026 classic-era version of original WoW (client 1.60.1, addon interface 16001). This skill ships a small, sourced knowledge base under `references/` and a dependency-free search script under `scripts/`. Both live inside this skill's own directory, so the skill works on any Hermes bot or profile.

Skill directory: ${HERMES_SKILL_DIR}

## When to Use

Load this skill for any question about WoW Forever: where something is, who gives or finishes a quest, what an NPC, vendor or trainer does, how to get from one zone to another, dungeon and raid levels, class and profession facts, or what changed in a patch or hotfix.

## Required first step

**For any question about a location, quest, NPC, item or route, the first tool call must be the terminal tool running the bundled search script.** Do this before reading reference files, searching the web, or answering from memory.

    sh "${HERMES_SKILL_DIR}/scripts/kb_search.sh" "<term>" [more terms...]

- Pick the key nouns from the question: quest name, NPC, zone, dungeon, item or spell.
- Several terms are matched as alternatives (OR), for example:
  `sh "${HERMES_SKILL_DIR}/scripts/kb_search.sh" "westfall" "boat"`
- Output lines look like `references/<file>.md:<line>:<text>`. Read the matching lines and the Sources line of that file.
- If the script prints `no matches`, or reports that `references/` is missing, go to the web lookup below.
- If `${HERMES_SKILL_DIR}` was not substituted, use the path shown as `[Skill directory: ...]` when this skill was loaded.

## Web lookup fallback

Use this only after the search script found nothing useful, or for "latest" questions the bundled notes may not cover.

Use Wowhead for game data and Blizzard for patch notes (see `references/sources.md`).

1. For NPCs, quests, items, coordinates, dungeons and other game data, use Wowhead's WoW Forever section, https://www.wowhead.com/forever (news at https://www.wowhead.com/forever/news). For NPCs, quests and items that Forever shares with Classic, Wowhead Classic pages such as https://www.wowhead.com/classic/npc=<id>/<name> and https://www.wowhead.com/classic/quest=<id>/<name> are useful; say when a fact comes from Classic data. Warcraft Wiki (https://warcraft.wiki.gg) is another reference when Wowhead has no answer.
2. For patch notes and hotfixes, use official Blizzard pages: the news index https://worldofwarcraft.blizzard.com/en-us/news and WoW Forever hotfix posts such as https://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-18-2026. Check the news index for posts newer than the dated ones in `references/sources.md`.
3. Community databases (https://foreverdb.net, https://classicwowforever.com) are secondary sources; label them as such.
4. Use the web search or page extraction tools if they are available. If no web tool is available, say the fact is not in the knowledge base and give the URL the user can check.
5. Cite the page URL for every fact taken from the web, and say when sources disagree.

## Rules

- Quote coordinates only if they appear in the knowledge base or on a cited page. Never invent coordinates, quest steps or NPC locations.
- Copy coordinates digit for digit from the line that names that NPC or objective.
- Travel advice must match the character's faction. The bundled routes in `references/zones-and-travel.md` are Alliance routes (boats and the Deeprun Tram). There is no road or bridge between the Eastern Kingdoms and Kalimdor.
- If the knowledge base and the web have nothing and you are not certain, say so instead of guessing.
- For "what changed" or "current patch" questions, search `patch` or the feature name first, read `references/patch-notes.md`, and name the source and date.
- Keep answers neutral and factual. Mention the date of the bundled data (see `references/sources.md`) when freshness matters.

## Bundled references

| File | Contents |
|---|---|
| `references/README.md` | Index of the knowledge base |
| `references/forever-vs-classic.md` | What WoW Forever is, new races, zones, rulesets, systems |
| `references/patch-notes.md` | Current version and dated patch notes and hotfixes |
| `references/zones-and-travel.md` | Zones by level and faction, Alliance boats, tram, routes |
| `references/quests.md` | Notable quest chains and pitfalls |
| `references/quest-coordinates.md` | Checked quest giver and objective coordinates |
| `references/dungeons.md` | Dungeons by level, new Forever dungeons, raids |
| `references/professions.md` | Profession ranks, camping, Merchant's Favor |
| `references/vendors-and-trainers.md` | Weapon masters, class trainers, riding, vendors |
| `references/warrior-guide.md` | Warrior milestones, specs, changes from Classic |
| `references/sources.md` | Every source URL, with fetch date |

## Keeping the data fresh

The skill has no scheduled jobs. `references/` is a dated snapshot. For newer information use the web lookup. Optionally, `scripts/refresh_live.py` downloads the Blizzard and Wowhead WoW Forever news pages into `references/live/`, which the search script also searches; see the repository README.

## Pitfalls

- Running the search from the wrong directory is fine: the script finds `references/` relative to its own location.
- Classic facts are not always Forever facts. Some entries are marked unverified for Forever; repeat that caveat.
- Do not treat the player's own coordinates as the target's coordinates.
