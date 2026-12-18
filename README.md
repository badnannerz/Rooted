# ROOTED

Current release: **v3.66 — Original black hub**. See [release notes](RELEASE-3.66.md).

ROOTED Arcade. Release v3.63 — consolidated Pure balance-overhaul beta.

- `rooted.zip`: v1.69 base game and audio archive.
- `coach170.js`, `build170.py`: v1.70 recruitment coach.
- `fieldguide171.js`, `build171.py`: v1.71 illustrated Formations encyclopedia and almanac.
- `lab172.js`, `build172.py`: v1.72 two-army battle lab, power calibration, specialist tribes.
- `presets173.js`, `build173.py`: v1.73 complete Battle Lab presets.
- `quick174.js`, `build174.py`: v1.74 quick number, shape and color configuration.
- `layout175.js`, `build175.py`: v1.75 compact Battle Lab, independent size buttons and filtered presets.
- `filter176.js`, `shape176.js`, `build176.py`: v1.76 inclusive color filtering and reversible shapes.
- `tap177.js`, `total178.js`, `build178.py`: recruit evolution taps, sorted shapes and live population total.
- `balance179.js`, `build179.py`: population mastery, full matchup names and copy team.
- `copy180.js`, `build180.py`: explicit bidirectional team copy.
- `powers181.js`, `build181.py`: true powers, acceleration classification and Normal cap 30.
- `build182.py`: Green Cascade buff and Purple Rupture nerf.
- `build183.py`, `modes183.js`: three/five/seven shape combat modes with seven construction slots.
- `build184.py`, `taunt184.js`: Formation Lab hold-to-toggle taunt shield and grey outlines.
- `build185.py`: progressive secondary recruitment rarity.
- `build186.py`, `pure186.js`: separate numberless Pure prototype.
- `build187.py`, `pure187.js`: Pure AI/Auto and searchable formation atlas.
- `build188.py`: Pure Rainbow fusion and health fill; shield-only taunt in both rulesets.
- `build189.py`: uncluttered Pure army name header.
- `build190.py`: unified Classic/Pure switch and distinct Pure theme.
- `build191.py`: delayed Pure shape recruitment and revised odds.
- `build192.py`, `pure192.js`: dedicated Pure Formation Lab.
- `build193.py`, `pure193.js`: Classic-style live Pure Formation Lab editor.
- `build194.py`: Pure secondary-color parity and normalized tribe strike budgets.
- `build195.py`, `pure195.js`: Pure three-recruit primary and shape matchup calibration.
- `build196.py`, `pure196.js`: three-recruit secondary parity by evolution tier.
- `build197.py`, `pure197.js`: Pure 3v3 first-attack armor and counter recalibration.
- `build200.py`, `pure200.js`: Pure income caps, irreversible evolution and support balance.
- `build205.py`, `patch205.json`: Pure support specialization and Spectral tuning.
- `build206.py`: touch-friendly Pure split controls.
- `build207.py`: Pure composite-only splits.
- `build208.py`: unified Pure combat rules.
- `build209.py`, `patch209.json`: Pure shape scaling and formation cohesion.
- `build211.py`, `patch211.json`: Pure alchemy, rarity and support timing.
- `build212.py`, `patch212.json`: wide formations, reversal and Pure Fives defaults.
- `build217.py`, `source217.xz`: exact v2.17 release source, reconstructing embedded assets by content hash; previous build chain preserved.
- `build218.py`, `coach218.js`, `style218.css`: adaptive recruitment, full-roster shop-to-army alchemy, persistent coaching preference and contextual build paths.
- `build219.py`, `bench219.js`, `bench219.css`: four reserve slots in every army size, compact bench layout and manual fusion confirmation.
- `build220.py`, `speed220.js`, `speed220.css`: separate Pure Speed Formations cabinet, timed CPU tournament and three-slot fusion/break station.
- `build221.py`: consolidate Scripture Arcade into the original bottom-left cabinet.
- `build222.py`: route the mobile interaction button through the latest cabinet dispatcher and give Speed its own action ID.
- `build223.py`, `speed223.js`, `speed223.css`: Speed Formations pacing, moving conveyor, ready gate, and two-player protocol.
- `build224.py`, `layout224.html`, `layout224.css`, `build225.py`, `build226.py`: compact drafting, disposable practice, countdown and Brown recipes.
- `build227.py`, `drag227.js`, `drag227.css`: Speed conveyor, army and station drag controls.
- `build228.py` through `build236.py`: formation feedback, arrangement tools, automatic evolution, Moon art and extended Speed shape set.
- `build237.py`: cumulative Speed shape pool, 3/5/7/9/10/10.
- `build_pure10.py`: historical Pure ten-shape prototype; now included in the production build through build243.py.
- `build238.py`: revised shape art, alternating and same-shape identities, wide formations and compact Grand Ability tooltip; supports `--prototype` for experimental Pure.
- `build239.py`: surviving-member Grand Ability scaling; `--prototype` builds experimental ten-shape Pure.
- `build240.py`: shape parity damage/HP tradeoff; `--prototype` builds experimental ten-shape Pure.
- `build241.py`, `fx241.js`, `fx241.css`: shape abilities and combat effects.
- `build242.py`: typed damage, resistance, penetration and color specialization; `--prototype` for ten-shape Pure.
- `build243.py`: promote ten-shape Pure to the standard release, retaining the v2.42 combat systems.
- `build244.py`: one-gold Pure shape adjustment, expanded coach patterns and opponent-aware CPU evaluation.
- `main`: production branch; `development`: tested development branch.
- `CHANGELOG.md`: release history. `DEPLOYMENT.md`: build and release instructions.

Play: https://rooted.sjanke1108.workers.dev/

### Formations Flip

Build the full game with `python3 build250.py dist rooted.zip`. Flip is off by default and can be enabled on the home screen or Pure Formations menu. Trim and Add remain available either way. Flip costs 1 gold and switches the entire army, bench, held recruit and shop. Classic and Speed retain their existing rules.


Current release: Pure is the sole Formations ruleset. Open index.html; pure.html redirects for old links. VS Friend uses two human seats and up to six CPU opponents.


Formation Book includes 1,293 unlockable recipes and personal Arena statistics saved locally.


## Current release — v2.93

Build with `python3 build293.py dist rooted.zip`. This incorporates v2.91 visual/audio polish, v2.92 cinematic and battle-music improvements, and v2.93 local career XP, 40 achievements and Arena/Speed lifetime statistics. The career system is cosmetic and does not change combat balance. The builder checks the exact source hash against the tested itch build.


## Current release — v2.96

Build with `python3 build296.py dist rooted.zip`. Formation Journey now has a persistent eight-region map and twelve playable encounters across Seedling Grove and Chromatic Woods. Includes campaign checkpoints, three-star challenges, regional medals, color crafting tutorials, and prism-themed scenery. Other modes and all original music remain intact.


## Current release — v2.97

Build with `python3 build297.py dist rooted.zip`. Formation Journey's Foundations act now contains 18 encounters across three completed regions, culminating in Ironroot Mountains, the 3s Mastery Medal, and Confluence Valley preview. Adds support lessons, Arcane puzzles and a four-player championship. All original music and other modes remain intact.


## Current release — v2.98

Build with `python3 build298.py dist rooted.zip`. Formation Journey includes four complete regions, 28 encounters and 84 possible stars. Confluence Valley introduces five-recruit armies, Lightning Bolts, Rainbow evolution, and a three-player championship. Every playable region now includes a fixed-shop crafting puzzle with exact target slots, budget, restart and persistent stars. All original music and other modes remain intact.


## Current release — v2.99

Build with `python3 build299.py dist rooted.zip`. Formation Journey includes five complete regions, 35 encounters and 105 possible stars. Astral Marsh adds Tier 5, Bastion, hybrid support lessons, a fixed-shop hybrid workshop, and a four-player championship. All original music and other modes remain intact.


## Current release — v3.00

Build with `python3 build300.py dist rooted.zip`. Formation Journey includes six complete regions, 42 encounters and 126 possible stars. Gilded Citadel adds Ninja Star, Gold and Platinum lessons, distinct economic rivals, Royal Mint crafting workshop and six-player championship. All original music and other modes remain intact.


## Current release — v3.01

Build with `python3 build301.py dist rooted.zip`. Formation Journey includes seven complete regions, 49 encounters and 147 possible stars. Shattered Expanse introduces seven-recruit armies, Star, dual-Arcane lessons, adaptive scout-based counter recruitment, Rift Foundry and a four-player championship. All original music and other modes remain intact.


## Current release — v3.02

Build with `python3 build302.py dist rooted.zip`. Formation Journey now includes all eight regions, 56 encounters, 168 possible stars and eight crafting workshops. The Eternal Root adds Tier 6, returning champions, reduced-health and Platinum trials, an eight-player championship, 7s Mastery and Rootkeeper career title. Original music and other modes remain intact.


## Current release — v3.03

Build with `python3 build303.py dist rooted.zip`. Beyond the Root adds Champion's Gauntlet, a separate New Game+ replay of all 56 encounters with Expert Arenas, and Endless Root survival with independent 3s/5s/7s saves and personal records. Unlocks after defeating the Eternal Root. Original campaign and music are preserved.


## Current release — v3.04

Build with `python3 build304.py dist rooted.zip`. Campaign refinement adds the defensive Four-point Crown without changing its abilities, gentler early championships, corrected campaign CPU difficulty and preserved rare/frozen shop recruits. Recruitment shows star objectives; Endless Root has coordinated late Platinum waves and explicit victory fatigue from wave 30. All eight workshops retain their verified solutions. Original campaign progress and music are preserved.


## Current release — v3.05

Build with `python3 build305.py dist rooted.zip`. Arena opponents now display shop tiers and a gold Tier Up graphic, with current tier in the scouting dialog. Occupied holding spots accept a free swap, returning the old recruit to the shop. Ordinary recruit taps select; press and hold opens details. Dedicated crafting tools retain their behavior.


## Current release — v3.06

Build with `python3 build306.py dist rooted.zip`. Formation explanations, army power and Lab stat breakdowns are collapsed by default. Crafting buttons show concise action names; hold for rules and evolution-dependent prices. Recruit tiles retain their normal stats during crafting.


## Current release — v3.07

Build with `python3 build307.py dist rooted.zip`. Sunny is an expressive Pure Formations shopkeeper companion with selective glowing upgrade recommendations, concise army summaries, named rival warnings and scout-specific counter suggestions based only on last revealed armies.


## Current release — v3.08

Build with `python3 build308.py dist rooted.zip`. Both split recruits sell for at least 1 gold, including old zero-credit recruits. Normal splits return 1g each; evolved splits retain the previous remaining credit on the evolved piece. Split fees remain unchanged.


## Current release — v3.09

Build with `python3 build309.py dist rooted.zip`. Pure Formations now has round and tournament reports featuring peak deployed army, highest estimated power, actual damage MVP, achievements and existing career XP/rank progress. Sunny narrates all eight Journey worlds and encounter openings, with dismissible reactions. Manual CPU battles offer Continue; automated and online play retain automatic pacing and can review the last battle during recruitment.


## Current release — v3.10

Build with `python3 build310.py dist rooted.zip`. All eight Journey regions now have walkable tile-based overworlds, a bouncing Circle avatar with fading hyphen trails, branching encounter paths, slowly breathing geometry and ephemeral flowers. Sunny accompanies the player; victories advance the avatar to the next main stage. Developer preview reveals all maps without unlocking battles or awarding progress.


## Current release — v3.11

Build with `python3 build311.py dist rooted.zip`. Journey now has the Crossroads hub, eight world portals and three persistent landmark discoveries. Portrait maps occupy the full viewport and scroll vertically; dedicated roads avoid unrelated stage markers. The player is a faceless bouncing Circle with fading trails. Binary Grove is the shared adventure theme, compressed to 551,227 bytes, with per-world music configuration. Battle music is unchanged.


## Current release — v3.12

Build with `python3 build312.py dist rooted.zip`. Portrait Journey maps are stretched vertically with staggered destinations, slower travel, and more ambient scenery. Each world has a square Crossroads return portal; returning places the player beside the matching world portal. Sunny consistently uses the original six-ray hexagonal design. Original audio and gameplay preserved.


## Current release — v3.13

Build with `python3 build313.py dist rooted.zip`. The Crossroads expands with campaign unlocks, including regional art, bridge and mountain connections, and a separate celestial hub beyond the Citadel. Shorter stage gaps, zoom toggle, clickable Sunny with 32 world-specific tips and jokes, nine assigned adventure tracks and independent Formations menu/Arena music selectors. Eight new tracks compressed to 3,415,805 bytes total.


## Current release — v3.49

Build with `python3 build349.py dist rooted.zip`. World music continues through Journey recruitment, battles, crafting and results without restarting. Regular Arena and menu music selectors are unchanged. All audio assets and tier-up prices are unchanged.


v3.49: stable multiplayer drag/scouting, reversible readiness, corner labels, shop-drop selling, revised gold progression.


v3.49: progressive support availability 18/20/22/24% at tiers 3–6; lesser hybrids prioritized above greater supports.


v3.49: slower career XP curve; level 50 cap at 142,100 XP; existing XP retained.


v3.49: Formation Builder in Pure Lab, with descriptive previews, named recipes and bounded real-combat strategic searches.


v3.49: deeper Formation Lab strategic searches, ranked alternatives and locked slots; restored shop tier costs 5/6/8/10/12, catch-up gold from round 6.


v3.49: show all scripted Journey shop stock up front; depleted slots remain visible.


v3.49: Arena health defaults 100/125/150 for 3/5/7 recruits; custom HP remains supported.


v3.49: dedicated Counters tab, shape/color/formation filters, paginated tested counters, either-team loading and measured explanations.


v3.49: provisional Phase 2 Pure secondary counter triangle and consecutive-ladder matchup bonus.


## Current release — v3.63

Build with `python3 build363.py dist rooted.zip`. Consolidates the tested v3.50–v3.63 experimental balance changes, including secondary and tertiary counters, Casal collector/conduit, formation scaling, Arcane coordination and Flip tuning. Audio and economy unchanged. Beta: physical mobile and online regression still outstanding.
