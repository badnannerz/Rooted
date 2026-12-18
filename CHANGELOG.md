# v3.63 — Consolidated balance-overhaul beta

- Pure secondary counter cycle Green > Purple > Orange > Green; refined chromatic specialization, support counter coverage, and formation bonuses for 3/5/7 recruits across evolutions.
- Pink and Olive specialize in their personal inherited powers. Casal collects living allies' native abilities: 100% primary budget, 75% combined other eligible color budget, component-weighted; inherits White/Black personal and neighboring effects and Brown bridging without recursive copying.
- Tune larger ladders, pyramids, Mythic bonuses, Flip shape balance and selected Arcane recipes; conditional mixed-color Arcane Counter Coordination rewards appropriate living companions.
- Retain existing shop, crafting and gold economy, existing audio, and previous Arena/UI changes.
- Final acceptance: 2,484 fresh combat battles and three completed CPU Arena matches; 60 Arcane recipes activated across all evolutions. All 15 packaged files match the locally reconstructed release byte for byte.
- Beta limitations: some army-size, tertiary and Flip matchups remain uneven; Formation Book examples need improvement. Physical Android multiplayer and persistent-save regression not verified.

# v3.49

- Pure: Green > Purple > Orange > Green; calibrate Green and Purple base damage and add conditional consecutive ladder vs same-corner formation advantage.
- 64 paired-side battles per focused case before and after; 5-6-7 favorable matchup aggregate win rates Green 63.5%, Orange 71.9%, Purple 75%. Not all evolution-specific targets met.
- Normal Green Star spam fell from 80/80 to 57/80 in a 21-color round robin; Cyan is now highest in this limited test (72/80).
- Speed unaffected by new modifiers. Formation Book and counter effect labels updated. Phase 3 will examine primary specialization and chromatic tertiaries.

# v3.48

- Dedicated Counters tab with target A/B, shape/color inclusion and formation filters, no shop-tier restriction.
- Page ten validated recommendations at a time; load either team. Rank by actual win rate, exclude exact mirrors, explain wins and losses using measured combat effects and stats.
- Independent paired battle seeds. Browser-tested Purple Star matchup, pagination and loading into Team A.

# v3.47

- Arena starting HP defaults to 100/125/150 for 3s/5s/7s. Changing recruit size updates recommended starting HP; manual override remains supported.
- Explicit scripted health and saved games unchanged. Verified health mapping, UI change handler, script syntax and ZIP integrity.

# v3.46

- Scripted Journey shops display every predetermined recruit instead of hiding excess stock behind tier slots. Purchased offers leave empty slots; standard Arena shop behavior is unchanged.
- Preserves all scripted inventories and puzzle solutions, with responsive multirow shop display.
- Verified fixed-stock slot invariants for 36 scripted stages, JavaScript syntax, ZIP integrity and unchanged non-HTML assets. Physical mobile layout not verified.

# v3.45

- Quick/Deep/Expert search depths, up to 30/90/180 candidates, independent finalist and original-team comparisons, up to three ranked recommendations.
- Optimize existing formations with individual slot locks, fixed evolution budgets, cancellation and matchup statistics.
- Restored starting shop upgrade costs 5/6/8/10/12g; loser gold remains disabled through recruitment round 5. Other assets unchanged.
- Verified final ZIP integrity and deterministic reconstruction from v3.44.

# v3.44

- Offline Formation Builder: natural-language descriptions, named recipes, patterns, evolution and flipped shapes; preview before applying to either team.
- Strategic generator interprets supported goal phrases and uses configurable roster, evolution, color, shop-tier and power constraints. Screens up to 30 candidates, validates up to five finalists with eight independent-seed battles each.
- Browser-tested descriptive examples, preview/apply and constrained search. Existing gameplay and music unchanged.

# v3.43

- Career progression starts at 500 XP and increases by 100 XP per level. Level 50 is the maximum, requiring 142,100 total XP.
- Existing career XP and achievements retained; displayed levels recalculated, and saved run baselines use the new curve.
- Maximum rank indicators replace next-level text at level 50. In-match shop progression and all XP awards unchanged.
- All 50 rank boundaries, all script syntax and ZIP integrity verified; all other packaged assets byte-identical.

# v3.42

- Support odds 18/20/22/24% at tiers 3–6.
- Pink, Olive, Casal each 1.2667/1.7/2.2% at tiers 4–6; greater supports individually rarer than these hybrids.
- Arena and Speed use the same new color progression; Formation Book rarity calculator and guide updated. Shape, Rainbow, Gold and audio assets unchanged.
- Tier 5 Pink chance per full refresh: 9.7138%, including the existing 4% Rainbow replacement. 200,000 simulated refreshes: 9.6235%.

# v3.41

- Persistent Arena drag controller and cleanup; drag recruits into shop to sell.
- Preserve opponent scouting on recruitment updates; hide friend microphone; reversible readiness; corner count labels.
- Loss bonus starts in recruitment round 6. Upgrade costs 5/7/9/11/13g, same round discount.

## v3.40 — Full Journey soundtrack restoration

- Restored all eight remaining Journey tracks from supplied originals at approximately 173–201 kbps stereo, 48 kHz. Audio streams preserved without re-encoding; checksums verified. All 13 soundtracks now retain high quality. Arcade Cozy's crossfade preserved.
- Build reconstructs eight original-quality files from 50 checksum-verified binary parts. ZIP integrity passed; no gameplay changes.

## v3.39 — Restore Binary Grove music

- Main menu and Seedling Grove now use the supplied original Binary Grove audio stream, approximately 179 kbps stereo at 48 kHz. Metadata removed without re-encoding; stream hash verified.
- Audio audit: Arcade Cozy 192 kbps stereo; Banana Blitz, Blade & Step and Formations approximately 175–179 kbps stereo. Hub World and seven remaining Journey world tracks are 24 kbps mono, pending original recordings. No other audio modified.
- ZIP integrity and audio/HTML checksums verified. Live deployment not tested.

## v3.38 — Restore Arcade Cozy audio quality

- Rebuilt the two-second equal-power crossfade directly from the original 192 kbps stereo MP3, exporting at 192 kbps stereo (1.20 MB, 50 seconds). Retains mobile audio activation and retry fixes. Seedling Grove and other soundtracks unchanged pending original recording.
- ZIP integrity and audio/HTML checksums verified; live playback not tested.

## v3.37 — Journey briefing pop-ups and Grove Arena

- Sunny's overworld and encounter narration, lessons, star objectives and workshop target armies are dismissible modal pages rather than persistent Arena panels. Objectives can be reopened from the top bar; workshop reset remains available.
- Seedling Grove encounters automatically use the same shaded, animated Grove Arena artwork, independent of the regular Arena appearance preference. Other Journey world themes remain unchanged.
- Compact portrait top bar preserves normal Arena board height. Browser verified pop-up sequence, dismissal across redraws, objective reopening, map Sunny, workshop target preview, landscape/portrait board and shop dimensions, and continuous Grove animation. No combat or save-format changes.

## v3.36 — Arcade music crossfade

- Arcade Cozy now has a baked two-second equal-power overlap between the original ending and opening. The approximately one-measure overlap produces a 50-second, 301 KB stereo MP3 at 48 kbps; first playback starts at the second measure. No second audio stream required.
- Preserves v3.35 startup and retry behavior. Local Chromium playback and loop-boundary tests passed; ZIP integrity verified. Live deployment not tested.

## v3.35 — Arcade audio startup reliability

- Arcade Cozy compressed to 48 kbps stereo, 313 KB, full 52 seconds retained. New asset name avoids stale cached audio.
- Preload before playback; respect first user activation, including touch release and click. Bounded automatic retry after transient playback failure; recover on subsequent interactions.
- Local Chromium test with actual audio bytes and injected transient failure passed cold startup, retry, mute/resume and cabinet switching. ZIP and audio checksums verified. Live hosting not tested.

## v3.34 — Color formation assembly rarity

- Models actual shop odds, legal color merge paths, recruitment consumption, support splits, compatible substitutions and tier access for tribes, color alliances and Menagerie links.
- Grand and Arcane rarity incorporates color votes and shape constraints. Grand and Arcane start at Rare. Updated 1,203 color-related ratings; 71 Legendary.
- Formation Book includes difficulty explanations and modeled scores, sharing rarity with Arena names and effects. All 1,428 entries passed recognition and rarity checks. Existing combat coefficients and shape rarity unchanged; model is an acquisition estimate, not observed recruitment frequency.

## v3.33 — Shape assembly difficulty

- Shape rarity uses base corners, shop availability, length, skip width and inverted-pyramid construction. Alternating pairs rank one tier above either matching host; consecutive ladders and pyramids cap at Epic.
- All 217 shape recipes checked for matching book/Arena rarity, reverse ladder consistency and alternating-vs-host ordering. 84 ratings changed; existing rarity-scaled rewards follow the new ratings. Added 'Why this rarity?' explanations. No new full combat tournament in this release.

## v3.32 — Shape rarity and skip-level patterns

- Shape hosts and alternating shapes capped at Epic. Consecutive pyramids capped at Epic; Legendary shape recipes include 29 skip-step pyramids and 8 difficult ladders.
- All 162 existing ladders/pyramids expose their exact searchable sequence, orientation, step and tactical reward. Existing discovery keys preserved.
- Rarity-scaled stat and tactic rewards include evolution scaling and reduced overlapping side-ladder bonuses. Speed excluded from combat tuning.
- 50,916 round-robin battles across 217 recipes in their smallest compatible arena size, all three evolution levels and both starting sides, with no errors. Separate bonus-off checks confirm several outliers still need tuning.

## v3.31 — Shape formation balance and Arcane orientation

- Rarity-scaled starting stat budgets for shape hosts, alternating shape alliances, ladders and pyramids; preserves stat distributions while limiting extreme mastery stacking. Speed excluded.
- Every Arcane recipe explicitly identifies its required anchor orientation; companions accept either orientation. All 60 recognized in browser tests.
- Sampled 217 shape recipes with individual bonuses enabled/disabled, 1,736 battles per final comparison version. Normal and Gold; not exhaustive. Existing collection and rarity assignments retained.

## v3.30 — Formation Book combat benefits

- Expanded details for every recipe: actual Grand effects, tribe and alliance perks, shape tactics, Menagerie links, Arcane abilities, and stat bonuses.
- All 1,428 catalog entries returned nonempty descriptions in browser checks. Rarity, discoveries, and combat remain unchanged.

## v3.29 — Continuous Grove breathing

- Arena uses the menu's real 4-second scale/opacity pulse and 5-second floating motif animation. Corrected the undefined drift keyframe on both menu and Arena.
- Animation phase survives Arena board redraws; mirrored sun, dark gradient and foreground controls unchanged. Reduced-motion preferences respected.
- Browser verified changing transforms over time and continuity through a real Arena rerender; no combat changes.

## v3.28 — Arcade Cozy

- Added the supplied 52-second Arcade Cozy track, compressed to 80 kbps stereo MP3 (521 KB), looping in the arcade hub.
- Existing cabinet and Journey music, audio preferences and combat remain unchanged. Build validates HTML and audio checksums.

## v3.27 — Grove Arena shading

- Optional Grove Arena now mirrors the title-screen dark gradient, with an additional 15% dark wash and a portrait-specific gradient. Foreground controls and recruits are unaffected; background animation is retained.
- No gameplay changes. Local browser Arena startup and ZIP integrity verified.

## v3.26 — Formation rarity overhaul

- Recipe difficulty estimates use shop tier availability, relative crafting effort, shape requirements and grand color-vote likelihood; thresholds are calibrated by family without splitting equal scores.
- Grand and Arcane begin at Rare; 29 of 378 grand recipes and 18 of 231 color alliances are Legendary. 98 of 1,428 catalog recipes are Legendary overall.
- Arcane browser uses unified rarity filters and colors; book and Arena use shared rarity lookup. All 1,428 entries verified for recognition and rarity agreement. No combat changes.

## v3.25 — Unified formation rarity

- All 675 tribes, color and shape alliances, and grand recipes have rarity classifications and collection progress tracking. Other catalog families also have rarity labels.
- Shared rarity colors in Formation Book titles, active formation names, recruitment celebrations, and battle introduction effects. Higher rarities use more elaborate celebrations.
- Existing discovery and battle records retained. All 675 recipes verified for recognition, collection, wins and rarity consistency.
- No combat balance changes. Exact release checksum verified by build325.py.

## v3.24 — Resonant Collective and formation collection

- All-Casal deployed tribes mirror opposing native powers at 90% and share 45% with adjacent living allies, with caps and no recursive copies.
- Targeted Olive, Casal support and selected offensive alliance tuning.
- Formation Book includes rarity filters and discovery/win tracking for 21 tribes and 231 alliances. All 252 recipes tested.
- Added tribe and collection milestone achievements; existing records retained.
- Exact release HTML checksum verified by build324.py.

## v3.23 — Base-color balance

- Isolated formation-free combat tests: 4,320 baseline, 4,320 first-pass, 4,320 final battles, all completed without engine errors.
- Reduced Chartreuse, Cyan, Magenta and Indigo attack/splash coefficients; improved Amber.
- Olive counters each incoming direct strike while alive at 52/60/68% strength with extra native-type penetration; counter damage cannot trigger another counter. Enemy retaliation protection still applies.
- Casal copies 100% of weighted native support abilities and converts 115% of its support-power budget into splash. No named alliance or tribe recipes changed.
- Exact tested release checksum verified by build323.py.

## v3.22 — Mirrored animated Grove Arena

- Optional Grove Arena reuses the exact live title-screen SVG, horizontally mirrored with the sun on the left, including drifting details and breathing animation.
- Original remains default; green recruit mats and plain controls retained. Animation respects reduced-motion preferences.
- 4,032 actual combat-engine battles across 231 alliances and 21 tribes, 3 and 5 shapes; no runtime errors. No combat tuning in this release.

## v3.21 — Grove Arena refinement

- Original Arena restored as the default; explicit saved Grove or Original preferences remain intact.
- Grove features faceted trees, layered woodland silhouettes, a golden sun and dark green shop/bench recruit mats.
- Existing controls, combat, audio and economy unchanged. Verified browser menu and CPU Arena startup. Exact HTML hash enforced by build321.py.

## v3.20 — Grove Arena

- Grove is the default Arena appearance: black background, geometric trees, understated recruit tiles, plain-text controls.
- Settings > Arena appearance selects Grove or Original; choice persists locally.
- Journey world styling and game rules unchanged. Exact release SHA-256 validated by build320.py.

## v3.19 — Alliances, tribes and Sunny

- 231 named color alliances, including 135 new pairings, and nine specialized tribe identities.
- Casal alliances emphasize support borrowing, with nonrecursive sharing; Bloodpetal Eclipse replaces the proposed Blood Moon name.
- Long-press recruit inspection presents Sunny's simplified color and shape explanations with a More details button.
- Build verifies exact release HTML SHA-256; existing audio preserved.

## v3.18 — Title, economy and compact Arena

- Title screen uses Seedling Grove scenery and grouped navigation.
- Tier-up prices: 5/6/8/10/12g; all tier income caps increased by 1g.
- Compact crafting, Reverse/Flip and top navigation; Journey label vertically aligned.
- Default menu music is Seedling Grove; saved selections and Arena default retained.
- Exact release HTML SHA-256 verified by build318.py; existing audio unchanged.

## v3.14 — Continuous World Music

- Resolves Journey stage music from its parent region, preserving the same looping audio element across overworld, recruitment, combat and results.
- Preserves regular Arena/menu selections, sound settings and existing audio assets.
- Chromium verified Binary Grove playback continuity and theme selection for all 116 encounter definitions; ZIP and inline JS syntax checks passed.
- No changes to tier-up costs or combat balance.

## v3.13 — A Growing World

- Adds progressive compact terrestrial hub, regional scenery reveals, bridge and mountain routes, and separate celestial hub for Worlds 7–8.
- Adds zoom toggle, shorter portrait spacing and forward camera framing.
- Adds clickable original geometric Sunny in all eight worlds with 32 rotating strategic, humorous and scenic comments.
- Assigns nine Journey tracks by world, including Binary Grove in World 1, and adds persistent independent Menu Music and Arena Music selectors. Eight new MP3s total 3,415,805 bytes.
- Chromium checks verified all nine music assignments, playback and mute, saved selectors, eight Sunny stops, portal visibility and 1,128 routes. All 17 scripts passed syntax checks; ZIP passed integrity checks.

## v3.12 — A Longer Journey

- Extends portrait maps with 270-unit spacing between destination rows, slow travel, and repeated regional scenery bands.
- Adds square hub return portals at all eight world entrances, returning to the matching hub destination.
- Restores Sunny's original geometric silhouette for shop, scouting, narration and report portraits.
- Chromium verifies eight return portals, Sunny's three expressions, portrait sizing and all 1,160 routes; syntax and ZIP integrity checks passed. Audio unchanged.

## v3.11 — The Crossroads

- Adds an explorable central hub with eight portals and three discoverable landmarks, Sunny commentary, persistent discoveries and locked-world preview support.
- Adds full-screen vertical portrait maps, camera follow, landscape layout, faceless Circle and dedicated travel junctions separating stage nodes from through-roads.
- Adds the shared Binary Grove adventure theme, 24 kbps MP3 (551,227 bytes), with per-world configuration. Original three music assets unchanged.
- Chromium tests verify hub exploration, locks, portrait and landscape layout, forge entry and developer preview. All 1,160 origin/destination routes tested for connectivity and clearance from unrelated encounter markers. Source and audio checksums verified.

## v3.10 — The Little Circle's Journey

- Keeps the eight-region world menu and introduces distinct walkable layouts for all eight worlds, preserving regional art and encounters.
- Adds bouncing Circle, fading hyphen trail, breathing scenery, sprouting geometric flowers, keyboard and touch navigation, automatic advancement after a main-stage victory, and Sunny narration.
- Adds persistent developer preview for exploring locked maps; actual locked encounters cannot be started and real campaign progress is not changed.
- Chromium verifies eight maps, stage entry, movement trail, controlled victory advancement and preview isolation. All 16 scripts pass syntax checks; original audio and secondary entry file preserved.

## v3.09 — Sunny's Journey & Battle Reports

- Adds read-only damage attribution, battle and cumulative run MVP, highest estimated deployed power, peak army snapshot, W/L/D, career achievement unlocks and XP/rank progress.
- Sunny narrates world entrances, encounter openings and results; dismissible narration, concise quips.
- Manual CPU rounds pause for Continue; last-battle review available during recruitment without slowing online or automatic play.
- Chromium tests verified narration, dismissal, actual combat report, Continue, peak snapshot retention, career XP and level-up, final report; all 16 inline scripts pass syntax checks. Audio preserved.

## v3.08 — Split resale floor

- Normal splits produce two recruits with 1g resale each; evolved splits retain at least 1g on both pieces.
- Existing zero-credit recruits now sell for 1g, with no save migration required.
- Split fees remain 1/2/3g; split-and-sell cannot exceed the original recruit's resale value in tested cases.
- Updates guide text. Chromium tested actual split and sell actions for all three evolutions and legacy zero-credit Blue Square; all 15 scripts pass syntax checks.

## v3.07 — Sunny, your tactical buddy

- Adds expressive geometric sun shopkeeper, concise own-army summaries and contextual quips.
- Selective gold glow for substantial affordable estimated improvements, not routine recruitment.
- Names particularly strong rivals and suggests two counter-building paths using last revealed builds only.
- Adds Sunny scouting speech bubbles; retains opponent tiers, detailed coach and Build Paths.
- Chromium portrait/landscape interaction checks and hidden-state isolation passed; all 15 inline scripts pass syntax checks. Audio assets preserved.

## v3.06 — Compact Formation & Crafting UI

- Collapses formation descriptions, Army All breakdowns, and Lab stat information; Grand ability retains a separate info button.
- Removes crafting gold labels from Split, Merge, Trim, Add and Shape/Color buttons; eligible recruits keep normal stats.
- Hold crafting buttons for 475 ms to reveal rules and evolution prices without activating tools. Shape details retain exact crafting prices and selected merge price when applicable.
- Chromium landscape and portrait interaction checks passed; all inline scripts pass syntax checks. Original audio preserved.

## v3.05 — Arena Controls & Scouting

- Displays all Arena contestants' current shop tiers, with an animated gold Tier Up indicator when rivals upgrade.
- Shows current tier alongside the previous army in opponent scouting.
- Allows free occupied holding-slot swaps; returns the previously held recruit to the selected shop slot.
- Ordinary tap selects or deselects; 475 ms hold opens recruit details, and dragging remains available. Explicit crafting modes retain their actions.
- Chromium interaction tests passed; all 13 inline scripts passed syntax checks. Audio assets preserved.

## v3.04 — Campaign Refinement

- Renames defensive Nonagon to Four-point Crown, with four peaks and nine vertices; preserves stance, stats and Arcane recipes.
- Eases Grove, Woods and first 5s championships, changes the first mastery objective, respects encounter CPU difficulty, preserves rare and frozen recruits, and recomputes shop base stats.
- Displays star objectives during recruitment and highlights champion identity.
- Adds coordinated Platinum formations and disclosed victory fatigue from Endless wave 30.
- All eight workshop solutions, 56 encounters, 168 star objectives, 60 Arcane recipes, frozen stock, fatigue checkpoint recovery and Crown rendering verified in Chromium. All 13 inline scripts pass syntax checks. Single-seed championship simulations are preliminary; full balance certification remains open.

## v3.03 — Beyond the Root

- Adds persistent five-recruit Champion's Gauntlet against eight escalating champion rosters.
- Adds New Game+ with separate unlocks and stars, Expert Arenas and all shape/tier availability; fixed challenges retain original solutions.
- Adds Endless Root survival for 3s, 5s and 7s, with separate checkpoints and records, evolving enemy rosters and health attrition.
- Chromium tests verify Gauntlet opening, controlled stage transitions, elimination, all survival sizes, save/resume and New Game+ record isolation. Full natural runs remain untested.

## v3.02 — The Eternal Root

- Completes the eight-region Formation Journey with seven final encounters, Tier 6, returning champions, half-health challenge and eight-player final championship.
- Adds Eternal Forge, a 44-gold seven-slot workshop requiring Platinum and Gold evolution, color and hybrid merges, and shape crafting.
- Adds 7s Mastery, Rootkeeper career title, finale presentation, two achievements and golden-violet geometric world-tree art.
- Two fixed combat trials and the workshop verified with three-star solutions; ten natural Arena rounds verify adaptive and economic recruitment; controlled Arena victories verify checkpoint and completion flow.

## v3.01 — Shattered Expanse

- Adds seven Area 7 encounters, seven-recruit armies, Star, Solar Crown and Tidal Constellation lessons, and a four-player championship.
- Adds scout-based adaptive counter recruitment, Rift Foundry workshop on 32 gold, animated fractured scenery, two career achievements and Eternal Root unlock.
- Five scripted combat trials and the workshop verified with three-star solutions; eight natural rounds verify adaptive recruitment; controlled championship victory verifies checkpoint and unlock flow.

## v3.00 — Gilded Citadel

- Adds seven Area 6 encounters, Ninja Star, Gold and Platinum fusion lessons, normal-only challenge, and six-player championship.
- Adds economic AI strategies, Royal Mint fixed-shop workshop with a 32-gold budget, golden scenery, two achievements, and 5s Mastery unlock.
- Three scripted combat trials and workshop tested with three-star solutions; controlled Arena victories verify progression. Nine rounds of a six-player match verify economic differentiation.

## v2.99 — Astral Marsh

- Adds seven Area 5 encounters, Bastion, Astral/Spectral/Umbral lessons, a support-free trial and a four-player championship.
- Adds Celestial Forge, the fifth fixed-shop workshop, with a 20-gold target involving hybrid and shape merges.
- Adds animated violet and turquoise celestial marsh scenery, two achievements and Gilded Citadel unlock.
- Five scripted combat trials and the workshop tested with three-star solutions; controlled championship victory verifies progression.

## v2.98 — Confluence Valley and Formation Workshops

- Adds seven Area 4 encounters, five-recruit armies, Tier 4, Lightning Bolts, Rainbow evolution, ladder/pyramid puzzles and a three-player championship.
- Adds exact-army crafting workshops in Areas 1–4 with fixed shops, budgets, live target slot feedback, restart and three-star objectives.
- Adds animated turquoise river and emerald geometric scenery; original music preserved.
- Five scripted combat trials and four workshops tested with three-star solutions; controlled championship victory verifies progression.

## v2.97 — Ironroot Mountains

- Adds six Area 3 encounters, White/Black/Brown support lessons, Hexagons, Guardian Grove and Divine Sanctuary challenges.
- Adds the 3s Mastery Medal, two career achievements, and Confluence Valley unlock.
- Adds animated crystalline mountains and themed battle scenery; all original audio preserved.
- Five scripted challenges tested with winning three-star solutions; controlled championship victory verifies unlock and save flow.

## v2.96 — Chromatic Woods

- Includes v2.94 campaign foundation and v2.95 Seedling Grove chapter.
- Adds six Area 2 encounters, secondary-color crafting, three-player arenas, Prism Keeper and two achievements.
- Adds animated prism forest scenery and themed battle lighting; preserves all original music.
- Verifies the exact release source from the v2.93 build.

## v2.93 — Career & Achievements

- Adds local cosmetic career levels, 40 achievements, Arena and Speed statistics and Formation Book discovery credit.
- Deduplicates completed rounds and tiers; excludes practice, Lab and spectators from career battle XP.
- Includes v2.91 visual/audio polish and v2.92 battle percussion and cinematic updates from the itch releases.
- Reproducible source builder validates v2.90 and v2.93 hashes and preserves all three music tracks.

## v2.90 — CPU Arena checkpoints and tactical AI

- Add one browser-local CPU Arena save slot, automatic checkpoints, Save & Exit, Continue Arena, overwrite confirmation and explicit abandon. Preserve recruits, shop, gold, round, standings, opponent and RNG state. Resolved battle resumes at next round; pause AUTO on resume. No online or Campaign checkpoints. Clear completed matches. Browser save/resume tests use a persistent-storage harness because live navigation is restricted.
- Normal/Hard tactical crafting evaluates evolved splits and shop-to-army merges with power, counter potential, evolution value, slot safety and gold cost. Respect planned upgrades and scale pressure threshold to arena shape count. In 15 controlled recruitment scenarios, candidate boards scored 137/180 against old planner; no full tournament validation.

## v2.89 — Evolved crafting prices and live costs

- Trim 1/2/3g and Add 2/4/6g for Normal/Gold/Platinum. Host action, affordability, CPU and advisor use identical cost. Inspecting a recruit shows exact crafting prices; eligible crafting tiles temporarily replace combat stats with exact price, including donor purchase for cross-zone merges. 1,416 rule assertions and browser pricing tests passed.

## v2.88 — Mixed evolution crafting (included in v2.89)

- Mixed evolution merges retain higher evolution and add 1g per tier difference. Evolved splits cost 2g/3g and preserve one evolved ingredient, with choice of retained color or Brown recipe; other ingredient Normal. Existing corner and compatibility rules retained. Local v2.88 was not published; both changes are included in v2.89.

## v2.87 — All-formation discovery collection and clearer triggers

- Formation Book now includes 1,293 engine-verified named recipes: shape, color, combined and general. Discover in active Pure Arena, with deduplicated recruitment-round appearances and battles, win/loss/draw totals, win rate, highest evolution and results by formation length. Filter and sort, and load any example into either Lab team. Preserve the dedicated Arcane browser and migrate previously tracked Arcane discoveries/wins; historical missing counts cannot be reconstructed. Local browser persistence; Lab, Campaign, Speed and spectating excluded.
- Formation tooltip and active strip explain exact matched colors/shapes and slots, including Siege Line's alternating Red/Blue sequence. No combat changes.
- All 1,293 examples passed engine activation checks; browser search, status filtering, Lab loading, deduplication and draw/exclusion checks passed. ZIP integrity verified.

## v2.86 — Arcane names and Lab picker

- Army titles prioritize active Arcane names rather than generic army labels; multiple Arcane names are joined. Preserve non-Arcane naming.
- Replace Lab Atlas shortcut with a recipe dropdown filtered by anchor shape, color and orientation. Load canonical three-unit Normal recipe into selected team only. All 60 recipes and both Lab team loading flows tested; ZIP integrity verified.

## v2.85 — One Formations engine, human multiplayer, stable Blitz HUD

- Remove Classic engine and ruleset switch. Pure is the only Formations ruleset; old ruleset links resolve to the single game. Preserve Pure saves, Lab, Flip, Speed and arcade cabinets. pure.html is a compatibility redirect only.
- Restore VS Friend: two human seats with 2–8 total contestants, 3/5/7 shapes, host-authoritative settings and combat, version checks and chunked message transport. Local bridge tests cover all 21 lobby settings and duel progression; public WebRTC signaling unverified.
- Banana Blitz VS HUD has fixed height and wraps/clips status text within it; canvas geometry remains constant at five tested viewports.

## v2.84 — Damage type indicator

- Reuse the Pure recruit attack indicator: crossed swords for physical, wand for magic, both for mixed. Respect actual damage type including color overrides, active Brown neighbors and combat snapshot data; independent of stance. No new badges or gameplay changes. Speed and Classic unchanged.
- 440 color/shape/orientation checks and live Arena/shop rendering passed; ZIP integrity verified.

## v2.83 — Same-color merging fix

- Pure shape merges are legal at Tier 1 and above. If Shape + Color is selected and matching colors or a hybrid-parent pair has no color-change recipe, merge shape only for 1g. A real combined recipe remains 2g. Color-only selection, matching evolution/orientation, corner cap and unrelated color restrictions unchanged.
- Updated crafting labels and guide. 22,562 automated assertions and 18 real Arena UI merge flows pass; ZIP integrity verified.

## v2.82 — Retaliation and specialized defense

- Pure direct retaliation limited to once per distinct defender per attack action. Pink may also counter after surviving splash HP damage, at 30/40/50% strength, with the same per-action cap and existing retaliation protection. No chain counter. Speed unchanged.
- Black follow-up direct damage reduction 22/40/55%; Umbral and Astral 12/24/35%. Defensive Sun follow-up guard 30/40/50% personal or 15/20/25% for teammates, strongest Sun guard only. No extra global counter damage.
- 5,976 controlled battle simulations including candidate rules and final build; 6,169 combat assertions. Arcane recipes disabled during controlled balance comparisons. ZIP integrity verified. Broader competitive balance remains pending.

## v2.81 — Three-unit alliances, multihit targeting and navigation

- All 96 named alternating-color alliances activate at three in Pure, with base perk rates 15/25/35/45/55% for lengths 3–7. Existing recipe modifiers and longer alliance strengths remain; no duplicate nested alliance. Speed retains four-unit minimum.
- Orange, Vermillion and Amber reroll weighted targeting per direct strike. Other colors retain living targets; Pentagon inherits color targeting. Retaliation can occur per direct strike in Pure. Speed combat behavior unchanged.
- Flip is enabled by default and located beside Reverse; once-per-round restriction and explicit saved disable setting retained. Quit confirmation covers Formations menu and matches, including Speed. Pure three-unit shape patterns are alternating, including Grand classification.
- 1,924 alliance checks, 165 targeting assertions, and three viewport navigation tests passed. ZIP integrity checked. Competitive combat rebalance remains pending.

## v2.80 — On-demand shopkeeper advice

- Move Coach and Build Paths from permanent Arena status strip into the clickable Sun shopkeeper. Preserve active formation status and optional shop highlights; responsive advice panel with back navigation.
- v2.79: Pure 3s A–B–A shape patterns count as alternating, not pyramids; build paths exclude three-slot pyramids. Full 5/7 pyramids and Speed unchanged.
- v2.78: Persistent Main Menu button with leave-match confirmation; collection progress retained.
- Browser tests pass for nine viewport/army combinations; ZIP integrity passes.

## v2.77 — Portrait Arena layout

- Expandable Pure crafting toolbar, 44px portrait buttons in four columns, vertical scrolling on short screens, landscape support.
- Browser checks pass at 320×568, 360×792, 390×844, 412×915 and 792×360 with 3/5/7-unit armies. No game-rule changes.

## v2.76 — Late-shape silhouettes

- Standard Octagon uses eight outward-curved petals. Flipped Nonagon uses a nine-vertex castle shield with two battlements and a central recess, superseding the local v2.75 hollow prototype. Flipped Decagon keeps the ten-point concave Sun.
- Existing names, corner classification, stats, crafting and Arcane recipes unchanged. Shared renderer checks and ZIP integrity pass; Pure version updated.

## v2.74 — Arcane collection and Decagon art

- Local Pure Arena discovery collection tracks each recipe's highest anchor evolution, battles and wins, with collection progress and discovery/evolution filters. Lab, Campaign and Speed excluded; auto-play counts; round results deduplicated.
- Flipped Decagon now uses a ten-point sun silhouette with concave curved sides. No combat or crafting changes; standard Star and Speed art unchanged.
- All 60 recipe activations and collection browser tests passed, including persistence, both player seats, duplicate prevention and the shared shape renderer.

## v2.73 — Formation Book

- Dedicated searchable visual book of all 60 standard and flipped Arcane recipes, difficulty ratings, evolution previews, favorites and direct loading into either Lab team.
- Full Formation Atlas remains accessible. All 60 recipes validated against engine; browser filter, favorites and independent Team B loading tests passed.
- No combat balance or crafting changes.

## v2.72 — Pure merging overhaul

- Shape merges cost 1g: same color, or hybrid plus direct parent (hybrid survives regardless of order).
- Valid color recipes cost 1g, preserving the first shape; Shape + Color costs 2g. Unrelated colors cannot merge. Rainbow may shape-merge only with Rainbow and retains its evolution wildcard.
- Army, shop and shop-to-army use the shared validator; equal evolution and orientation, ten-corner cap. Split, Trim, Add, Flip, Classic and free Speed crafting rules remain unchanged.
- Updated crafting guide, buttons and ten-shape transformation preview. 20,876 assertions passed; 1,704 legal combinations, no browser script errors.

## v2.71 — Crafting difficulty and Arcane balance

- All 60 Arcane recipes have a displayed difficulty rating and band, based on sampled shop availability and modeled crafting routes.
- 25 recipes receive targeted changes or evolution-effect tuning. Spirit Trident gains shared vampirism and stronger healing; Crimson Edge adds direct damage; Briar Rampart adds modest mitigation; Venom Cascade gains stacking penetration and damage.
- 7,200 baseline and 3,600 candidate combat simulations (including reverted and superseded candidates); all 60 activation, orientation, and Speed exclusion checks pass. Mean absolute distance from provisional rarity-based target falls from 7.45 to 5.65 percentage points. Spirit Trident remains a follow-up target.

## v2.70 — Pure balance and Arcane retest

- Diamond damage +95/135/150%; Decagon personal retaliation protection 15/30/55%, ally 4/7/11%; Star damage +55/75/75%.
- Event Horizon copying reduced; Conduit example recipes use White and Black companions.
- Azure Seal heals from any recipe member’s counters at 18/30/45%; Sanctuary Seal adds 6/10/15 points vampirism and converts 24/40/60% of healing to armor (existing cap retained).
- 4,320 focused before/after combats, 3,840 Arcane-versus-Arcane screening battles, 84,000 sampled shop slots, and all 60 activation/orientation/Speed exclusion checks passed. Tournament ranks depend on roster and opponent sampling, not just Arcane power.

# ROOTED release history

## v2.69 — Pure Flip balance overhaul

- Individual flipped shape tuning; Four-point Star direct attacks partially penetrate shape mitigation. Standard and Speed shape mechanics and 60 Arcane recipes unchanged; once-per-round arena Flip retained.
- Matched mixed-army benchmarks with Arcane disabled: flipped wins increased from 158/432 to 227/432 across two sets of rosters. Diamond still struggles in same-shape comparisons; Decagon remains strong. 1,723 regression checks and 108 Arcane combat simulations passed; archive integrity verified. Live deployment unverified.

## v2.68 — All 60 Arcane formations and round-limited Flip

- Nine new Pure-only flipped primary recipes for Four-point Star, Nonagon and Decagon; total 60 (30 standard, 30 flipped). Speed remains Arcane-free.
- Flip stays free, but each arena player can flip only once per round. CPU and coach respect the restriction; Lab toggles remain unlimited.
- 108 matched combat simulations and 1,723 checks; syntax and archive verification passed. Numerical balance remains provisional. Live deployment unverified.

## v2.67 — Second flipped Arcane wave

- Twelve new Pure-only flipped recipes across Diamond, Shield, Three-point Star and Heptagon. 51/60 total. Speed remains Arcane-free.
- 144 matched combat simulations and 1,714 targeted checks; Lab, Almanac, JS syntax and ZIP checks passed. Initial numerical strength remains provisional. Live deployment unverified.

## v2.66 — First flipped Arcane wave

- Nine Pure-only flipped recipes across Ring, Lens and Inverted Triangle. Standard and flipped anchors require matching orientation; companion corners remain orientation-neutral. Almanac previews and Lab loading support flipped recipes, explicitly enabling Flip on selection when off. 39/60 total recipes; Speed remains Arcane-free.
- 108 matched combat simulations, 1,303 targeted checks, browser Lab integration, JS syntax and archive checks passed. Initial ability values provisional. Live deployment unverified.

## v2.65 — Complete standard Arcane collection

- Six new Pure-only recipes: Crimson Citadel, Azure Fortress, Crimson Ricochet, Golden Shuriken, Radiant Crown, Celestial Tide. Each of shapes 8–10 now has all three primary anchors. Total 30 standard recipes. Existing orientation rules retained; Speed stays Arcane-free.
- 270 combat simulations and 1,378 checks; syntax and archive integrity verified. Initial balance provisional; full arena and live deployment unverified.

## v2.64 — Second Arcane wave

- Twelve new Pure-only recipes: Obsidian Fortress, Guardian Grove, Amethyst Aegis, Venom Cascade, Amber Tempest, Infernal Forge, Divine Sanctuary, Verdant Renewal, Crimson Communion, Midnight Storm, Crimson Thunder, Storm Circuit. All scale with anchor evolution. Almanac, Lab and power estimator now cover 24 recipes. Existing orientation matching retained. Speed remains Arcane-free.
- 432 combat simulations and 1,552 targeted checks; syntax and ZIP integrity passed. Initial balance values are provisional. Live deployment unverified. Planned: remaining six standard recipes, then 30 distinct flipped recipes.

## v2.63 — Arcane formations Pure only

- Disable Arcane formation detection, battle activation, titles and estimated Arcane power in Speed. Pure recipes and effects unchanged; guide specifies Pure-only. No changes to Grand Formations or ordinary alliances.
- 396 targeted browser-engine assertions and 36 Speed combat smoke tests covering all 12 recipes and three evolution levels; no page errors. JavaScript syntax and ZIP integrity passed. Live deployment unverified.

## v2.62 — Casal Conduit

- Preserves existing offensive color Echo; copies 80% of applicable personal support abilities before position weighting, strongest per ability. Converts weighted support power into splash, with Astral reactive healing and Reprisal. Splash bypasses physical and magic resistance, not shields or damage guards. Brown and Cyan unchanged.
- Pure/Speed matched benchmarks vs Brown: support neighbors 32/96 to 41/96; offensive neighbors unchanged at 6/24. 846 assertions, syntax and ZIP checks passed. Live deployment unverified.

## v2.61 — Arcane Formations

- 12 named Arcane formations across Moon, Circle, Triangle and high-corner primary anchors. Exact anchor color; companion colors unrestricted; coexist with Grand formations and end when the anchor falls. Lab and Almanac recipes added.
- Ordinary outside splash gains a half-strength second neighbor; Vermillion strike damage -6%, Casal borrowed splash +15%, Pink vampirism +15%. Pure and Speed share the combat changes. ZIP and source SHA-256 verified; live deployment not verified.

## v2.60 — 22 colors

- Pure and Speed: six craft-only tertiary colors (Chartreuse, Cyan, Magenta, Indigo, Vermillion, Amber) made by reinforcing secondaries with constituent primaries. Missing-primary + secondary still makes Brown. Pink, Olive and Casal are offensive support colors, craftable and rare Tier 4+ recruitment. Pink inherits 65% of White's vampirism/protection with half-strength neighbor coverage; Olive retaliates per direct incoming strike at 42/48/55% strength and inflicts 25/35/45% healing reduction on attackers that damage HP; Casal converts neighbors' native offensive budgets into additional splash and borrows limited healing/counter strength. No default taunt for these three.
- 18 parent-to-new-color alliances, 22-color formation masks, weighted Grand votes (added primary twice), all color guides, Lab controls, Atlas and matchup pool updated. Speed merges deterministic; Pure recipes and prices retained.
- Final 11,236 targeted checks, 324 matched Pure battles and 108 Pure/Speed-flagged combat smoke battles. Browser engine and Lab exercised via injected HTML; no page errors. JS syntax and ZIP integrity verified. Balance is provisional; full arena/economy and live deployment unverified. All three music tracks preserved.

## v2.59 — Crafting economy and Speed merge rules

- Pure: Trim 1g, Add 2g; shape merge 1g for same color or 2g for different colors; color merge adds 1g. UI, shop-to-army merges and CPU planner use the updated costs.
- Speed: one free merge combines corners and deterministic color; matching colors, hybrid plus parent, primary plus primary, and any primary plus secondary (Brown) are legal. Other pairs blocked. Equal evolution and 10-corner cap retained. Separate split scopes unchanged; CPU uses the same merge recipe.
- 276 Pure and 5,623 Speed targeted pricing, recipe and action assertions passed with unrelated runtime hooks mocked. JavaScript syntax and ZIP integrity verified. Full browser checks blocked by environment; live deployment and arena economy balance unverified.

## v2.58 — Astral Reprisal

- Astral gains 25/20/10% extra retaliation damage and vampirism on actual counter HP damage, half to neighbors before positional weighting; strongest Reprisal applies, additive with Black counter bonus. Wounds reduce healing and Reprisal cannot revive lost population. Existing abilities unchanged; applies to Pure and shared Speed engine. Updated descriptions and power estimate.
- Reproduced recommended 432-battle Pure benchmark: Normal 66/144, Gold 79/144, Platinum 112/144; overall 257/432 versus 229/432 baseline. 39 targeted ability assertions, JS syntax and ZIP integrity passed. Browser, dedicated Speed tournament and live deployment unverified.

## v2.57 — Umbral hybrid balance

- Umbral inherits 75% of Black's counter and wound benefits, with 10% stronger Menagerie sharing and 15% stronger native retaliation. Spectral, Astral and parent colors unchanged. Applies to Pure and shared Speed engine.
- Direct matched support battles: baseline 16/54, initial stronger proposal 40/54, selected moderated profile 30/54. Broader benchmarks: baseline 18/108, selected 20/108. 48 ability assertions, six combat smoke tests, JavaScript syntax and archive integrity passed. Full browser and live deployment unverified.

## v2.56 — Black and White support identities

- Black: +50/80/120% personal extra retaliation, 30/45/60% healing reduction on actual HP damage. White: 50/75/100% personal retaliation protection and 20/30/40% vampirism. Each grants half to neighbors before positional weights. Strongest identical benefit wins. Umbral inherits 50% of Black, Spectral 70% of White, Astral 50% of both. Applies to Pure and shared Speed combat engine.
- Focused paired benchmarks: Black Octagon 24/48 to 18/48, White Octagon 31/48 to 21/48; Umbral 2/24 to 0/24, Spectral 13/24 unchanged, Astral 12/24 to 16/24. Further tuning warranted. 138 ability checks, six engine smoke tests, JS syntax and archive integrity passed. Full browser and live deployment unverified.

## v2.55 — Pentagon and neighbor Flurry

- Pentagon triples native strikes, granting living neighbors half the personal bonus at full positional coverage. Coverage caps at 100%, partial final strikes scale damage proportionally, and other Pentagons may receive the aura. Extra-hit damage remains 25/35/45%; penetration and flipped Shield unchanged. Power estimator updated.
- 5,760 paired homogeneous benchmark battles: wins 1,300/2,880 to 1,657/2,880 (45.1% to 57.5%). Another 288 mixed benchmark battles: 65/144 to 84/144. 24,648 ability assertions, JS syntax and archive checks passed. Live deployment and browser gameplay unverified.

## v2.54 — Pentagon Flurry

- Standard Pentagon gains one additional personal Flurry strike at its existing 25/35/45% extra-hit damage. Neighbor aura, penetration and flipped Shield unchanged. Power estimator uses the increased strike count.
- 1,056 paired engine battles across v2.53/v2.54: armored benchmark wins 83/384 to 95/384; mixed formation wins unchanged at 66/144. 28,080 ability assertions, syntax and archive checks passed. Browser and live deployment unverified.

## v2.53 — Formations balance

- Pure/Speed: Purple damage multipliers reduced 20%; Black grants living neighbors outgoing retaliation +25/40/60% at full coverage. Yellow, Green, Orange and standard Pentagon gain 10/15/20% physical armor penetration each, capped at 50% total. Bastion mitigation rises to 25/35/45%; flipped alternate unchanged.
- 4,680 homogeneous, 10,368 mixed and 1,440 finalist battles completed; 768 additional paired Pentagon matchups. ZIP and syntax checks passed. Browser and remote deployment unverified.

## v2.52 — One-gold taunt toggle

- Gray Shield toggles any effective taunt for 1g at Tier 3+, in Classic and Pure. CPU affordability and guide updated. Flip remains free. Local ZIP and all music retained; isolated action and syntax checks passed.

## v2.51 — Taunt toggle and free Flip

- Gray Shield can enable or disable innate taunt; explicit state persists through Flip and crafting. Flip costs no gold. Lab taunt toggles remain free.

## v2.50 — Optional Formations Flip

- One full-game release, with optional Flip disabled by default. Home and Pure cabinet settings share a saved preference.
- Trim and Add remain available regardless of Flip. CPU and Lab respect the setting; Lab uses team-wide controls only.
- All three music files retained; cabinet music uses the standard Formations name.
- JavaScript syntax, ZIP integrity and isolated action tests passed; full browser gameplay and live deployment are unverified.

## v2.48 — Shape-only Formation Lab Matchups

- Pure and experimental Duality: new Matchups tab with shape-only formation previews, 3–7-shape selector, ±5–50% estimated-power filter against the other team, closest-power/typed-counter/variety sorting, pagination and one-tap loading of the selected team.
- Candidate pools use the actual power estimator, with legal shapes, color patterns and evolution levels; Duality includes both stances. Typed counter sorting is heuristic, not a simulated win-rate guarantee.
- Node VM tests loaded both actual Pure engines and verified all five size pools, power filtering, sorting, preview markup, pagination, selected-team loading and original Bolt art. Browser navigation blocked by environment policy; visual/mobile and live network testing not independently verified.

## v2.47 — Experimental Duality Bolt art

- Restore the original flat-top seven-corner Lightning Bolt, leaving its defensive Heptagon and Star/Decagon unchanged.

## v2.46 — Experimental Duality: Flip plus Trim/Add

- Restore one-gold Trim and Add alongside global Flip in the standalone experiment. Shape adjustment preserves stance, color, evolution and equipment, with normal fusion confirmation. Both CPU planners evaluate all three actions. 4,537 logic checks and browser control tests passed. Production remains v2.44; live multiplayer unverified.

## v2.45 — Experimental Duality (separate build)

- Optional standalone Pure experiment replaces Trim/Add with a one-gold global Flip. All owned and shop recruits share the stance, future offers inherit it, and mixed-orientation merge/fusion is rejected. Teal/brown background follows the stance; Lab allows individual flips. Native damage type is preserved while offense/defense and shape abilities change. Star becomes offensive, Decagon defensive; Hexagon flips to a three-point star.
- Browser tests: 376 assertions, 60 controlled mirror battles, draft UI and Lab checks, two CPU drafting smoke tests. Broader balance and live multiplayer remain unverified. Production remains v2.44.

## v2.44 — Shape adjustment and CPU counterplay

- Pure only: Trim/Add adjusts a shop or owned recruit by one corner for one gold, preserving color, evolution and equipment. Host validates gold, identity, phase and bounds; human fusion confirmation retained. Speed and Classic crafting unchanged.
- Pure Normal/Hard CPU evaluates typed resistances and prior-round damage mix, considers paid shape adjustment and can plan ten-corner patterns including skip-three formations. Speed CPU considers prior completed-round opponent profiles and active adjacent rearrangements without reading current hidden drafts.
- 1,573 adjustment/counter assertions, browser UI checks, 30 Pure drafting rounds across before/after planners, 60 controlled head-to-head battles (48 updated planner wins), and two full Speed CPU tournaments (166 fights). Small controlled sample, not comprehensive AI certification. Live multiplayer and deployment remain unverified.

## v2.43 — Unified ten-shape Pure

- Promote the complete v2.42 ten-shape Pure prototype into production. Retain Speed Formations, unique shape abilities/evolutions/graphics, typed damage, penetration/resistance, color specialization, shape parity, skip-three formations and Grand Ability attrition. Classic retains its existing rules.
- Remove the prototype label and update the Pure guide version. Browser tests passed: 240 seeded combat simulations, 28,000 assertions, all ten combat visual effects, 30,000 shop rolls, crafting and Lab shape selection. Live multiplayer and remote deployment remain unverified.

## v2.42 — Physical and magical combat

- Pure and Speed: odd shapes alternate physical and magic penetration; even shapes alternate magic resistance and physical armor. Damage uses 100/(100+effective resistance), before temporary shield absorption. Physical/magic applies to direct, collateral and retaliation damage. White/Spectral magic, Black/Umbral physical, Astral mixed, Brown adapts to nearby living non-Brown allies. Existing color effects retained.
- Selected resistance 16/28/40 and penetration 12/22/32%; color specialization adds 6/10/14 resistance and 5/8/10% penetration. Shield and resistance are separate. Power estimates account for resistance and penetration; guide and recruit labels updated.
- Compared three profiles in 1,152 seeded battles; 192 matched damage-type counter tests; final 444 combat simulations with 51,335 assertions. Shape effect rendering checks passed. Controlled results are not a full tournament balance certification. Classic mechanics unchanged. Live multiplayer and remote deployment unverified.

## v2.41 — Inherent shape abilities

- Circle rush, Moon ally shields, Triangle personal and adjacent attack, Square innate taunt and HP, Pentagon extra hits, Hexagon ally vampirism, Bolt chain lightning, Octagon personal mitigation, Ninja Star outward ricochet, Star retaliation protection. Normal/Gold/Platinum progression. Positional 100/50 or 75/75 coverage and living-source auras.
- Lightning Bolt replaces Heptagon in Pure as well as Speed; Classic retains Heptagon. Distinct combat graphics for all ten effects in regular battles and Speed replays.

## v2.40 — Offensive and defensive shapes

- Pure and Speed: odd shapes receive 1.10× existing damage and 0.90× existing maximum HP; even shapes receive the inverse. Applied once after mode-specific shape scaling, shared by combat and power estimates. Attack timing, aggro, crafting and formation abilities unchanged. Classic unchanged.
- 1,443 stat combinations checked and 576 before/after battle simulations in production and prototype. Controlled adjacent same-shape matchups favored the higher-corner even teams; not a comprehensive balance sweep. Live multiplayer and deployment unverified.

## v2.39 — Grand Ability attrition

- Pure and Speed Grand Ability potency scales with the fraction of original members still alive, disabling below two. Revival restores the revived member's share. Starting formation stats and already-applied healing/armor remain intact; Classic unchanged.
- Browser tests in both production and prototype builds: 17,396 rate and combat assertions, 48 seeded battles, all tested formation sizes and ability families. No broad balance sweep or live multiplayer certification.

## v2.38 — Shape identities and wide formations

- Moon crescent and Ninja Star reference-inspired art; Speed uses seven-corner Lightning Bolt, while Pure retains Heptagon. Octagon replaces the previous eight-corner Bolt. Experimental Pure retains ten shapes.
- Skip-three (step four) ladders and pyramids, including evolved formation cohesion tuning. Skip-four excluded. Tested 144 Speed and 144 experimental Pure red-team matchups against same-shape comparators; results indicate strong wide formations, not comprehensive balance certification.
- New same-shape specialties and alternating-pair identities for the extended shapes. Compact Grand Ability dialog.
- Browser checks passed for shape art references, formation recognition, Lab controls, and ability dialog. Live multiplayer and remote deployment not independently verified.

## v2.37 — Shape tier progression

- Speed shape pool now unlocks corners 1–3, 4–5, 6–7, 8–9, 10 at tiers 1–5 respectively; Tier 6 retains all ten with adjusted odds. Crafting remains unrestricted by tier. 60,000 seeded roll checks passed.
- Separate experimental Pure ten-shape builder retains the ordinary economy, extends shop pools and crafting, attack timing, aggro, HP/damage, and Lab shape choices. Browser checks passed for 30,000 shop rolls, 117 shape/color/evolution stat combinations, merge/split, formation detection, combat, and Lab selection. Prototype is not production Pure; no broad balance or live multiplayer certification.

## v2.36 — Three-point Ninja Star

- Ninja Star uses a three-point starburst with six recessed vertices, for nine distinct corners. Flat-top Lightning Bolt retains eight corners; Star retains ten. Geometry and browser rendering checked.
- No further combat or recruitment changes from v2.34.

## v2.28–v2.35 — Speed Formations refinements

- Muted formation recognition effects and a practice progress bar.
- Optimize, Reverse and insertion gaps for army arrangement.
- Automatic fusion, draggable evolution-break hammer, compact crafting bench and black/brown/teal background; Lightning Bolt mascot.
- Moon replaces Lens naming and shape art across Formations modes.
- Speed-only Lightning Bolt, Ninja Star and Star extend the shape progression to 8–10 corners. Natural availability: Bolt 1% at tier 4; Bolt 3% and Ninja Star 1% at tier 5; Bolt 5%, Ninja Star 3% and Star 2% at tier 6. Crafting can reach them earlier. Extended attack timing, damage, health and aggro.
- Browser interaction, shape combat and geometry checks performed; live multiplayer transport and Cloudflare deployment not independently verified.

## v2.27 — Speed drag-and-drop

- Drag recruits between conveyor, army/reserve and fusion station; occupied conveyor slots swap in Move mode. Merge mode combines the dragged ingredient into the target using Shape, Color or Both, including direct conveyor merges. Tap controls retained.
- Touch and mouse pointer gestures; stable recruit IDs, host-validated atomic actions, expired or stale targets rejected. Practice changes remain isolated.
- Browser tests passed for touch and mouse recruitment, merge, return, swap, station transfer, reset, live draft, duplicate/stale/locked action checks, and simulated two-browser guest recruitment and return. Live network transport and deployment not independently verified.

## v2.26 — Brown crafting and countdown

- Speed-only ordinary Color/Both merges accept secondary + missing primary to produce Brown. Normal even-shape Brown color/both splits yield Red, Yellow and Blue; dedicated station color break works at all shapes and evolutions. No changes to regular Formations.
- After every practice phase, show 3, 2, 1, GO! with the restored army and initial conveyor visible.
- Browser checks: 29 Brown recipe assertions, solo practice isolation and next-tier army retention, simulated two-browser practice ready gate and real guest draft after reset. Live transport and remote deployment not independently verified.

## v2.25 — Practice before every tier

- Twenty-second local mock drafting with the upcoming conveyor and a temporary copy of the army and station; no actual resources, scores or lock-in bonuses change. Ready skips practice, requiring both humans online or timeout. Reset before countdown. Includes first tier.

## v2.24 — Shape-first drafting

- Large conveyor and deployed army, four reserve slots and three fusion slots side by side. Remove draft roster and explanatory text; compact controls. Portrait and landscape browser layout checks.

## v2.23 — Speed Formations pacing and friend tournaments

- Default initial tier duration 60 seconds, selectable 20/40/60 seconds; each subsequent tier adds five seconds. Five-second stationary preview and GO at each tier. Conveyor moves continuously, with Slow (half original speed) and Fast (original speed) settings.
- Pure-style palette and controls, clearer lock-in button, individual battle results after each tier. No automatic continuation.
- Two humans plus six CPUs use the existing Friend World transport. Host sets shared timers and conveyor speed, validates guest actions, and synchronizes results. Both humans must continue before the next tier.
- Browser tests passed for countdown, preview, conveyor motion, all timer presets, results and continuation. Two-browser message-bridge tests passed for handshake, guest recruitment, results and ready gate. Live WebRTC transport could not be established in the test environment; actual two-device connections and remote deployment remain unverified.

## v2.22 — Speed cabinet interaction fix

- Rebind the A / Interact button to the current interaction dispatcher rather than the pre-Speed captured function. Give Speed Formations its own action ID so it cannot fall through to Scripture's generic arcade action.
- Reproduced the bug on v2.21; browser regression checks on v2.22 passed for mobile A, direct cabinet tap, walk-to-cabinet tap, keyboard, Scripture and regular Formations. Cabinet positions and combat rules unchanged. Classic-to-Pure navigation and remote deployment not independently verified.

## v2.21 — Consolidated Scripture Arcade

- Keep only the bottom-left Scripture cabinet at (5,10). It opens the full Scripture Arcade menu, with learning, reviews, sequencing, chapter mastery, whole-book trials and Psalms access. Remove the four redundant cabinets; the arcade keeper and all five other game cabinets remain.
- Browser checks confirmed exactly six game cabinets, walkability of the four removed tiles, and the Scripture menu on initial entry and reentry. No study progress or combat rules changed. Remote deployment unverified.

## v2.20 — Speed Formations

- Separate numberless arcade cabinet, default Fives and optional Threes. Eight-player offline CPU tournament, six timed tiers, one elimination per tier until the three-player finale. All survivors keep their recruits. No power threshold or gold economy.
- Continuous conveyor adds one recruit every 1.15 game seconds, increasing from three visible slots to eight. Fives tier limits 22/24/26/28/30/32 seconds; Threes 16/18/20/22/24/26. Lock-in order grants 15/12/9/6/4/2/1/0% ATK and HP for the current tier; timeout grants zero. Highest power receives 5% opening armor. All contestants use the same seeded recruitment stream.
- Four reserve slots, free shape/color/both merging and splitting. Normal even-corner recruits can split; Gold and Platinum cannot ordinarily split. Shape-based combat and estimated power scaling make easily crafted small shapes weaker, particularly evolved circles. Regular Formations retains its existing rules.
- Separate three-slot Fusion / Break station. Three matching recruits evolve; Gold and Platinum may be reversed into three matching lower-tier recruits. Red + Yellow + Blue of the same shape and evolution combine into Brown; Brown breaks back into those primaries. Brown color/both splitting from the normal even-shape tool also produces three primaries. The tray never auto-fuses or fights; automatic board fusion remains optional.
- Browser checks passed for cabinet entry, station controls, all 42 Brown shape/tier/mode round trips, ordinary split restrictions, evolution reversals, capacity, and live combat multipliers. Initial timer comparison covered 12 seeded CPU tournaments, 996 battles including tiebreakers, across three Fives timer profiles and one Threes profile. Initial tuning, not human playtest validation. Online Speed multiplayer is not implemented. Remote deployment unverified.

## v2.19 — Crafting bench and fusion confirmation

- Pure and Classic now give every combat size four reserve crafting slots: Threes 7 total, Fives 9, Sevens 11. The bench is a compact second row beneath the deployed formation, with unified ordering and cross-boundary fusion. Reserves never participate in combat or appear in scouting snapshots.
- Compatible triples are detected automatically, but manual players confirm before evolving. Keep separate leaves the recruits untouched and a Fusion ready button permits later confirmation. The host validates the current board signature. CPU opponents and CPU Auto retain automatic fusion.
- Purchases, held purchases, splits, AI recruitment, shop-to-army alchemy, and Build Paths account for the expanded capacity. Order optimization uses bounded safe insertion search for inventories larger than seven.
- Browser checks covered all sizes in both rulesets, confirmation/decline, CPU fusion, maximum capacity, bench-only and cross-boundary behavior, split capacity, full-roster alchemy, deployed-only combat, and compact landscape layout. No combat stat or Grand Ability balance changes. Live two-device multiplayer and remote deployment are unverified.

## v2.18 — Adaptive Pure AI and Build Paths

- Pure Normal/Hard arena AI and CPU Auto retain the established early recruitment planner. From round 7, a crowded army considers short multi-action plans for upgrades, evolution and rebuilding, including temporary formation disruption. The search uses current resources and previous opponent builds rather than hidden future shop rolls. Low health makes the search more conservative.
- Shop-to-army merges work at seven occupied slots, using the normal valid recipe and evolution rules and costing the shop recruit purchase plus the selected merge attributes. Select an army and shop recruit in Merge mode, or drag the shop recruit onto the occupied army slot in Merge mode. Ordinary standalone recruitment and splitting still require capacity.
- Persistent Coach ON/OFF in Formations setup and during recruitment. Disabling coaching hides unsolicited advice and recruit highlights without removing formation information.
- Pure Build Paths opens an optional contextual panel with affordable next actions, matching-copy evolution targets, and reachable formation suggestions using owned units, shop stock, held units, round and tier. Estimated power is not a win probability.
- Browser smoke tests for Pure and Classic passed. A controlled 20-round recruitment comparison (four seeds per army size, Normal difficulty, no battle losses) produced mean final power 862 → 1126 (Threes), 1190 → 1286 (Fives), 912 → 1149 (Sevens). This is an economy/heuristic comparison, not an arena win-rate test. No combat balance changes. Live multiplayer and remote deployment remain separately unverified.

## v2.17 — Arena scouting and dominant-color Grand Formations

- Includes the v2.14 support coverage changes: outside supports reach the nearest teammate at 100% and the next at 50%; interior supports reach each adjacent teammate at 75%.
- Replaces the old Grand Formation passives with 36 core abilities based on six shape families and six underlying color identities. Secondary colors and support hybrids decompose into constituents; tied dominant colors divide potency equally. Grand abilities are available in Threes and scale with formation length and evolution. Ability names are clickable; the Almanac and Lab show their effects.
- Arena standings support desktop hover and mobile tap to scout the last deployed enemy army, including shapes, colors, evolution, taunt, formation, and Grand Abilities. Current recruitment choices and reserves remain hidden.
- Exact release assets verified against the tested v2.17 archive using the supplied v2.12 preview as the asset source. Production deployment and live two-device multiplayer require separate verification.

## v2.12 — Wider Pure formations, reverse controls and Pure Fives default

- Pure now recognizes corner steps 1, 2 and 3 for valid ladders and pyramids, including inverted pyramids. Evolved wide-step cohesion calibrated; step two +24 points for Gold/Platinum, step three +24 Gold/+33 Platinum. Formation Lab reverses both directions reliably. Arena Reverse reorders deployed recruits only and leaves reserves intact.
- Pure is the default ruleset and five deployed recruits are its default army size. Classic remains explicitly selectable, keeps its seven-recruit default, and both toggles carry the current setup selections. Classic combat unchanged.
- Preview combat and touch checks retained. Final release verified with browser-engine startup/toggle checks, JavaScript syntax, ZIP integrity and reproducible SHA-256 from v2.11. Live deployment unverified.

## v2.11 — Pure alchemy, rarity and support timing

- Includes v2.10: Brown-family adjacent ATK/armor support is spread over seven evenly timed pulses per cycle; ordinary White has additional small-shape guard; Prismatic amplification is 1/1.8/2.75. Black and formation cohesion unchanged.
- Brown can be made from Red + Green, Blue + Orange or Yellow + Purple; its 1g split chooses one complementary recipe uniformly via game RNG. White and Black can split into two half-corner units of their own color. Normal and even-corner restrictions retained; primary and Rainbow splits prohibited.
- Spectral is the rarest natural color where available. Rainbow refresh odds now 2.5/4/6% at shop tiers 4/5/6. Updated alchemy previews and rules.
- Exact tested preview promoted. 13,876 engine checks, 12,000 Brown splits, 240,000 shop refreshes in validation; support balance tested in v2.10. Release rebuilt from v2.09 with matching SHA-256; JS syntax and ZIP checks passed. Classic unchanged except version label. Live deployment and multiplayer unverified.

## v2.09 — Pure shape progression and formation cohesion

- Fix inverted pyramids in Formation Lab and combat, with the same pyramid reward and central commander as upright pyramids.
- Gold and Platinum damage and HP scale with corners; Circle retains faster initiative but is weakest overall in matched-color shape tests. Opening armor reduced to 12%/22% HP per additional corner. White vampirism uses a shallower shape curve.
- Complete recognized shape patterns gain 10/12/15% average intrinsic ATK and HP cohesion based on lowest evolution tier, plus 8% direct/splash damage against irregular armies of at least three recruits.
- Brown, Umbral and Spectral receive a shallow 0–10% high-corner support gradient; Spectral-specific reductions preserved.
- Exact tested preview promoted without further balance changes. Release ZIP matches preview contents byte-for-byte; JavaScript syntax and ZIP integrity checked. Classic unchanged except version label. Live deployment unverified.

## v2.08 — Unified Pure army-size balance

- Apply Threes calibration across Pure: shape counters, primary and Purple adjustments, temporary opening armor, no Chromatic Alliance, Spectral link and adjacent buffs at 60% and 55%, Rainbow Prismatic multipliers 1/2.5/5. Existing Mythic recipes preserved. Pyramids and custom shapes have no new directional counter; smaller armies still qualify for all non-formation rules. Tier income caps 6/7/8/9/10/12 verified across Pure.
- 279 targeted checks across one to seven recruits; ZIP verified. Classic unchanged except version label. Larger army win-rate calibration is not guaranteed by shared coefficients; live deployment unverified.

## v2.07 — Pure composite-only splits

- Split costs a flat 1g; Normal composites with even corner counts divide into equal shapes and the two recipe ingredients. Red, Blue, Yellow, White, Black, Brown, Rainbow and evolved recruits cannot split. Shared resale credit and single shield preserved. Shape and Color selectors are now exclusive to Merge. No popup or duplicate touch action.
- 1,092 eligibility checks plus portrait and landscape Chromium touch tests passed. Classic unchanged except release label; combat balance unchanged. ZIP integrity and JavaScript syntax checked. Live deployment not verified.

## v2.06 — Pure touch-friendly split controls

- Pure shares Shape and Color selectors between Merge and Split. Tap a highlighted Normal recruit once to split exactly the selected attributes. No split popup; native click handler avoids pointer-release/click duplication. Costs and eligibility shown by selected scope; evolved splitting still prohibited, merging unchanged.
- Verified shape-only, color-only and combined splits and subsequent merging in Chromium mobile touch emulation in portrait and landscape. Classic unchanged except release label; both scripts pass syntax checks and ZIP integrity verified. Live deployment not verified.

## v2.05 — Pure support specialization

- Consolidates v2.01–v2.05 tested previews. Black, White and their hybrids regain innate taunt. Black-family self retaliation reduction 50/75/100%; direct guard ranges 20–21/25–26/28–29%, splash guard 7–8/9–10/11–12%, with a shallow corner gradient. Reduced follow-up guard, adjacent retaliation protection and counter damage.
- White family replaces regular healing with adjacent vampirism, stronger at low corners, offsetting retaliation first. Resurrection preserved. Spectral receives 70% vampirism and 85% White direct guard; 3-recruit links at 60% and adjacent buffs at 55% native strength. Brown's original sharing preserved. Innate taunting support families no longer gain temporary opening armor in 3v3.
- Tested preview unchanged except release labels. Classic unchanged. Previous preview simulations and targeted checks completed; release syntax and ZIP integrity verified. Live deployment not verified.

## v2.00 — Pure economy and support balance

- Pure only: round income caps by shop tier 6/7/8/9/10/12g, including round bonuses but excluding sales. Gold and Platinum recruits cannot split by any method; compatible same-tier merges remain allowed. Normal splitting unchanged.
- Pure three-recruit armies: Chromatic Alliance disabled; Menagerie and other formations remain. Spectral link strength reduced to 85%, adjacent attack/armor buffs to 75%. Rainbow Prismatic package scales 1x/2.5x/5x instead of 1x/3x/9x. Native Rainbow support and fusion wildcard preserved. Ordinary supports unchanged.
- Consolidates tested v1.98–v2.00 previews. Previous recruitment simulations (3,000 runs) estimated median round 23 for three Platinums under each of the three recruitment strategies with the new economy; simulations assume survival, no loss bonus, and common primary Circle fusion targets. Not a guarantee of actual matches.
- Field Guide and support power estimates updated. Classic mechanics unchanged. Release HTML equals tested preview except release labels; syntax and full ZIP integrity verified. Live deployment not verified.

## v1.97 — Pure 3v3 first-attack armor

- Gold recruits gain 22% max HP per extra corner beyond Circle in separate temporary opening armor; Platinum gains 35.2%. Protects against the first incoming enemy action including repeated strikes and splash, excluding piercing damage. Expires after that action, the recruit's first action, or opening cycle; never refreshes. Cyan dashed outline and guide, Lab starting stats and power estimate updated. Power gives 35% credit for the temporary pool.
- Primary and shape matchup coefficients recalibrated. Final Circle suite (2,592 battles): Normal 44.0%, Gold 53.5%, Platinum 55.6%. Final 9,216 matchup battles: primary 68.8/65.6/68.8%, secondary 53.9/47.9/47.9%, shape cycle 71.0/69.3/68.9/64.4%, diagonals 53.0/50.6%. Comparable aggregate targets, not every matchup. Twelve seeded larger-army snapshots identical to v1.96; Classic unchanged except version. Both scripts syntax checked, full ZIP integrity verified. Live deployment not verified.

## v1.96 — Pure three-recruit secondary parity

- Pure 3v3 only: Purple direct/splash multipliers 87.5% Normal, 93.5% Gold, 103.5% Platinum. Retaliation, Green, Orange and neutral secondary affinities unchanged. Power estimates and Field Guide updated.
- Independent 4,320 battles per version: Purple over Orange 50.4%, Purple over Green 52.2%, Orange over Green 49.3%. Primary triangle reproduced exactly on the prior suite; shape directional rates 65.7/67.6/68.3/70.1%, diagonals 48.1/45.9%. All twelve larger-army seeded snapshots unchanged; Classic engine version-only. Syntax and ZIP integrity pass. Live deployment not verified.

## v1.95 — Pure three-recruit color triangle and shape counter square

- Applies only when both armies start with three deployed recruits. Primary color matchup calibration targets 67/33; shape counter cycle Alternating → Down ladder → Same shape → Up ladder → Alternating, with opposite pairs near even. Opening shape class persists through casualties; regular and odd/even ladders qualify. Existing formation bonuses remain.
- Final actual-engine comparison: 27,648 battles per version across all six attack colors, three evolution tiers, adjacent and skip ladders, both alternating orientations. Primary win rates 69.4/70.9/66.5%; shape directional rates 65.9/67.4/67.1/69.7%; diagonals 47.9/46.3%. Secondary color coefficients unchanged; three-recruit secondary parity remains imperfect.
- CPU/Auto counter scoring, Lab matchup hint, combat labels and guide updated. 12 seeded five/seven-recruit battle outcomes and final snapshots identical to v1.94. Classic engine version-only change, both scripts syntax checked, ZIP verified. Live deployment not verified.

## v1.94 — Pure secondary-color parity

- Pure only: neutral mutual affinity between Green, Purple and Orange. Purple 205% direct / 48% neighbor splash; Green 66% per strike / 6% splash; Orange 70% per strike. True Green and Orange tribe flat strike/splash bonuses shared across average native hit count.
- Final actual-engine validation: 5,760 secondary-color battles across eight ladder arrangements and all evolution tiers, alternating sides. Purple vs Orange 48.8%; Green vs Purple 52.5%; Orange vs Green 49.3%. Size-specific variance remains. Primary colors unchanged; separate 5,760-battle audit confirms primary triangle is not consistently 67/33.
- Guide updated; power and CPU consume shared role/formation coefficients. Both engine syntax checks and ZIP integrity pass; Classic unchanged except version label. Live deployment not verified.

## v1.93 — Live Pure Formation Lab layout

- Sticky two-team comparison with responsive portrait/landscape layout, live shapes, full army names and power, independent size and copy controls.
- Classic-style Shapes, Colors, Recruits and Battle tabs; immediate shape/color selector updates, reverse and inverted pyramids, selected-slot editing. Pure atlas, evolution, taunt and replay retained.
- In-memory Chromium checks in 390×844 and 792×360 viewports: shape, color, evolution, sticky preview and single battle passed without page errors. ZIP integrity and source hashes verified. Live deployment not verified.

## v1.92 — Dedicated Pure Formation Lab

- Pure setup now has a direct Formation Lab button. Two independent editable armies (3–7 shapes), complete names, power, shape/color pattern controls, individual edits, evolution taps, long-press shield taunt and bidirectional copying.
- Load recipes from the Pure atlas; exact starting stats and active rewards, real-engine 1/20/100-battle simulation and health-fill replay. No population fields. Classic Lab and combat unchanged.
- In-memory Chromium mobile viewport: 26 assertions and 20 battles passed, including long-press, atlas loading and team independence. File navigation blocked; live deployment not verified.

## v1.91 — Pure shape recruitment progression

- Pure fresh recruit shape weights, in Circle/Lens/Triangle/Square/Pentagon/Hexagon/Heptagon order: T1 60/40/0/0/0/0/0; T2 40/35/25/0/0/0/0; T3 34/32/26/8/0/0/0; T4 29/28/25/18/0/0/0; T5 23/21/22/22/12/0/0; T6 18/17/18/20/17/8/2.
- Delays Pentagon to T5 and Hexagon to T6; Heptagon exceptionally rare at T6. Shape merging and all combat coefficients unchanged. Classic engine unchanged except version label. Updated Pure economy guide.
- 1.2 million actual shop-shape generator rolls match expected probabilities; both engines pass JS syntax and ZIP integrity verified. Full browser and live deployment not verified.

## v1.90 — Unified Classic/Pure toggle

- One entry page and a Classic/Pure switch in Formations match setup. Switching reloads the same page with the selected isolated engine and preserves HP, arena, shape mode, difficulty and speed.
- Pure uses dark teal backgrounds in setup, recruitment and battle; Classic retains its original theme and no health bar. Previous pure.html links redirect to the unified entry.
- Rulesets and saves remain isolated; Pure remains local CPU/Lab only. No combat changes.
- Both engines and loader pass syntax validation, mode selection and settings-transfer unit tests pass, ZIP integrity verified. Full browser navigation blocked locally; live deployment not verified.

## v1.89 — Pure army name layout

- Pure: full-width wrapping army name, without the mode/build/reserve legend or last-action status text competing for space. Auto and journal controls remain on a separate row.
- Classic gameplay and rendering unchanged; no health bar added. Pure retains color-draining health.
- Both JavaScript scripts pass syntax checks and ZIP integrity verified; browser layout and live deployment not verified.

## v1.88 — Rainbow fusion, shield-only taunt, Pure health fill

- Pure fusion allows Rainbow to substitute for any missing color while requiring matching shapes, evolution tiers and all non-Rainbow colors. CPU and Auto recognize wildcard opportunities.
- Both rulesets remove innate taunt from Black and its variants; Gray Shield is the source of taunt. Other abilities retained.
- Pure only: recruit silhouettes show remaining HP as color filled from the bottom. Classic retains numbered shapes and its previous HP display.
- 825 targeted checks passed, including 18 CPU/Auto recruitment turns. Browser and live deployment not verified.

## v1.87 — Pure AI and illustrated formation atlas

- Pure AI and player Auto value exact shape/color/tier matches, reserve fusion potential, deployed formation power, and public opponent traits. Easy uses a smaller search budget; intentionally weak levels remain weak.
- Number-based pursuit and recruitment hints removed from the Pure planner. Harder AI can purchase a useful taunt shield when resources permit.
- Pure Formation Atlas covers 2,933 engine-verified native recipe variants, with every named formation family, size filters, search, paged SVG recipes, rewards and Lab loading. Arbitrary wildcard substitutions are not exhaustively enumerated.
- Tested 18 CPU/Auto turns across three deployment sizes and three difficulty levels, 2,933 recipes, and 103 previous prototype regressions. Both HTML outputs match the local build. Full browser and live deployment not verified.

## v1.86 — ROOTED Pure prototype

- Classic v1.85 remains default. Separate numberless Pure ruleset, local CPU and Formation Lab; independent local storage. No Pure multiplayer.
- Fixed 10 ATK / 20 HP, Gold 3.5x and Platinum 10x before modifiers. Population no longer affects formations or combat. Shapes and colors define recipes.
- Automatic evolution requires three adjacent identical shapes, colors and evolution tiers, including Rainbow. Shape/color merging and splitting retained.

## v1.85 — Progressive secondary color rarity

- Secondary odds among ordinary primary/secondary rolls: 0/5/10/20/30/40% at shop tiers 1–6. With the unchanged 15% support share at tiers 3–6, base secondary odds per fresh slot are 0/5/8.5/17/25.5/34% before rare Rainbow replacement.
- Removed guaranteed secondary recruits. Independent fresh-slot color rolls; held stock preserved. Special-color and Gold event probabilities unchanged; rare replacement now selects uniformly from fresh slots.
- Applies to all combat sizes and updates in-game help and economy reference. No combat coefficient changes.
- Validated JavaScript syntax, 1.2 million base color rolls and 180,000 shop refreshes. Browser and live deployment not verified.

## v1.84 — Formation Lab taunt toggle

- Hold a recruit for at least 500 ms and release to toggle its real taunt shield. Tap still cycles evolution; Shift+Enter or Shift+Space is a keyboard alternative.
- Grey shape outline indicates active taunt without hiding Gold/Platinum trim. Native Black-family taunt remains inherent.
- Applies to both teams and battle replays; invalidates old simulation results. No combat balance changes.
- Eleven targeted interaction checks and JavaScript syntax passed; full touch/browser testing not yet verified.

## v1.83 — Three, five and seven shape modes

- Match setup selects 3, 5 or 7 deployed units; all seven construction slots are retained for building and fusion.
- Reserve units do not fight, contribute formation bonuses, or provide adjacent combat abilities. Deployment order can be changed during recruitment.
- Match-wide mode applies to CPU and online players; army power, inspection, auto-build and optimization use deployed units. Seven remains default; campaign unchanged.
- Passed 112 targeted engine checks and JS syntax validation. Full browser and live deployment not yet verified.

## v1.82 — Green and Purple balance

- Green Cascade: 60% ATK per hit (was 54.46%), 11% adjacent splash per hit (was 9%); unchanged hit counts.
- Purple Rupture: 110% ATK (was 117.39%), 42% adjacent splash (was 50%); both scale by evolution tier as before.
- Battle Lab power and borrowed powers use the shared role coefficients. Updated tooltips and guide.
- 600 targeted engine simulations across two releases and six scenarios, alternating starting side; Green improved in all six. No full-roster or browser validation.

## v1.81 — True powers and accelerating patterns

- Exponential patterns use integer powers of the starting base; population 1 uses exponent zero and a selectable base.
- Three-term doubling (1–2–4, 4–2–1 and scaled variants) and its mirrored peak/valley recipes count as accelerating, not exponential. Three-recruit accelerating ladders now receive bonuses.
- Normal population cap 30; six recruitment tiers now span 1–5, 6–10, 11–15, 16–20, 21–25, 26–30.
- Retuned exponential bonuses and mastery; combat and power estimate share the live resolver. Battle Lab and Field Guide generate power recipes and respect evolution caps.
- Local JavaScript syntax and targeted pattern checks passed; browser integration and live deployment not yet verified.

## v1.80 — Explicit bidirectional Battle Lab copy

- Both Copy A → B and Copy B → A buttons always visible; no team switching required. Destination becomes editable. Exact independent roster copies with new recruit IDs; previous simulation results invalidated.
- Browser tests passed for both directions, independent editing, simulation reset and mobile landscape. No balance changes. Version v1.80; ZIP CRC validated and deployment checks expected HTML SHA-256.

## v1.79 — Population mastery and Battle Lab matchup tools

- Equal-number formations earn real additional per-recruit ATK and HP based on matched population and formation length; growth is linear through population 25 then slows and caps. Population 1 unchanged. Five Normal alternating Green/Purple Heptagons at population 25 improve from 1,520 to 2,250 estimated power; population 1 remains 1,112.
- Descending additive ladder defense multiplier scales with minimum population, reaching 1.5x at base 13 and approaching 1.65x at high population. Five-slot 25–22–19–16–13 benchmark increases from 2,049 to 2,310 power. Existing power estimator consumes the updated combat stats; specific counter matchups can disagree with generic power.
- Full live matchup title uses actual army names, including Grand titles. Copy other team button duplicates the exact roster into selected team with independent recruit objects and IDs, and invalidates previous simulations.
- Browser tests passed for both copy directions, independent editing, slider/title updates, battle and portrait/landscape. Twenty battles per configuration verified the high-population army's combat improvement. Version v1.79; ZIP CRC verified and build asserts expected HTML SHA-256.

## v1.78 — Live total population

- Number tab shows the sum of all recruit populations in the selected army, including live updates while dragging the base slider and after switching teams, changing patterns or editing recruits.
- Includes v1.77 evolution taps and shape dropdown ordering. Browser tests passed for total preview, committed total, independent teams, tier cycling, population caps, slider, simulation invalidation and portrait/landscape. No combat changes. Version v1.78; ZIP CRC validated, build checks exact HTML hash.

## v1.77 — Tap-to-evolve recruits

- Tap any recruit in the live team preview to cycle Normal, Gold, Platinum and back to Normal. Population respects the new tier cap; Rainbow remains 1. Team header separately selects team; power and formations recalculate and old simulations clear.
- Starting and second shape options sorted numerically (Lens correctly at two corners).

## v1.76 — Inclusive color discovery and reversible shapes

- Single selected color matches every preset containing it; multiple selected colors retain exact-set matching. Length, Grand and search filters still apply. Valid Rainbow and Brown-style bridge variants retained.
- Shape tab defaults Ladder to ascending and Pyramid to a peak; one Reverse button toggles descending ladder or inverted pyramid. Removed separate down/valley buttons.
- Starting-shape selector shifts the current pattern while preserving spacing and parity, with only legal choices through seven corners. Alternating shapes also have a second-shape selector. Numbers, colors and tiers preserved.
- Browser tests verified Purple discovery (55 recipes, 12 Grand), exact pair filtering, Rainbow and bridge filters, reversal, starting corners, parity, independent armies and battle-result invalidation. Combat rules unchanged. Version v1.76; ZIP validated and reconstructed HTML matched exactly.

## v1.75 — Compact two-team Battle Lab and exact-color preset browser

- Sticky live army cards with power, active formation names and independent 3–7 recruit buttons. Resizing preserves recognized shape/number/color patterns where legal and explains necessary adjustments; the other team remains unchanged.
- Single Shape, Number or Color tab replaces stacked editors. Manual recruit editing, battle comparison and lower pre-built formation browser remain available.
- Preset filters combine 3–7 slots, Grand/non-Grand classification, search, exact physical color sets and check/uncheck all. All 13 colors included. Valid size and wildcard/bridge variants are checked by the actual resolver; Prismatic Link supports Brown, Umbral and Spectral bridges with Rainbow and an eligible donor.
- Browser checks passed for live previews, both independent size controls, formation filters and bridge variants, pattern editing, portrait/landscape layout and battle simulation/reset. Combat rules unchanged. Visible version v1.75. ZIP and reconstructed Cloudflare assets match exactly.

## v1.74 — Quick Battle Lab configuration

- Quick number pattern and direction controls: equal, alternating, additive, accelerating, exponential, ascending, descending, pyramid and inverted pyramid. Population slider preserves differences or exponential ratios while respecting individual evolution caps.
- Quick shape controls: same, alternating, ladders, pyramids, inverted pyramids, reverse, odd/even/consecutive corners. Inverted shape layouts are experimental and do not gain a dedicated combat bonus.
- Same-color, alternating (independent first/second color selectors), Chromatic starting color/direction and distinct per-slot color choices. Actual active formation names, bonuses and army power recalculate after edits.
- Independent team editing, existing presets and simulations retained. Browser tests passed for transformations, caps, colors, formation labels, team independence and simulation invalidation. Version v1.74. No changes to combat rules. Standalone ZIP and reconstructed build assets match byte for byte.

## v1.73 — Complete Battle Lab formation presets

- Independent Team A and Team B dropdowns include all 281 Almanac recipes, grouped by nine families, including all 79 Grand entries.
- Selecting a recipe replaces only that team, opens its editable recruit controls and recalculates strength. Custom edits preserve both teams independently, mark edited presets as custom and invalidate old simulation results.
- Removed the old family-only preset selector. Almanac loading remains supported. No changes to combat rules or formation balance.
- Browser tests verified all 281 recipe loads, both dropdowns, every family, Grand selections, manual editing, team switching, simulation and result reset; no runtime errors. Visible version v1.73, tested standalone ZIP and reconstructed deployment assets match exactly.

## v1.72 — Two-army laboratory, power calibration and specialist tribes

- Includes v1.71's new illustrated field guide, 281 validated recipes, navigation and 13-color codex.
- Independently edit two hypothetical armies; run 1, 20 or 100 actual-engine battles, alternate starting sides, view win/draw counts and replay the first battle. No match state changes.
- Blend prior army-power model with calibrated attack, health and retaliation estimates. In 300 held-out paired battles on final rules, predicted winner accuracy improved from 267/300 to 277/300; independent 180-battle random test tied the previous model at 170/180. Power is not win probability.
- True same-color tribes receive tier-aware specialist rewards and increased native counter affinities. Hybrid and Rainbow substitutions retain base tribe rewards; the six native attack budgets are unchanged.
- Matched seven-slot tribe vs alternating alliance benchmark (264 battles per tier): Normal 98 to 141 wins, mixed evolution 91 to 122, Gold/Platinum 84 to 133. More advanced mixed-color patterns remain formidable. Additional matched-structure comparison: five-slot evolved tribes won 101/264, seven-slot evolved ascending dual structures 168/264, pyramid structures 61/264. Matchup-dependent, not a universal tier list.
- Tested all 281 recipes, 35 pages, landscape/portrait browser checks, team editing, battle replay, batch simulation, merge preview and match isolation. No runtime errors observed.
- Visible release version v1.72; deployment script asserts the tested HTML hash and reproduces all standalone ZIP assets. Live deployment pending Cloudflare confirmation.

## v1.71 — Illustrated Formations field guide

- Replace old scrolling Info with 12-section button navigation, persistent Home/Back/Close and match-independent overlay.
- Add all 13 color profiles with engine-derived attack and support values, tier diagrams and matchups; shape timing and evolution charts.
- Add 281 validated illustrated Almanac entries: 14 number rules, 7 same-shape, 21 alternating-shape, 51 ladder/pyramid examples, 18 color/special entries, 78 alliances, 9 Duals, 78 color-pair Grands plus Trinity, and 4 Mythics.
- Add searchable recipes, number calculator, individual recruit editor and hypothetical formation lab, actual merge/split preview, strategy and current-army reference.
- Update visible game header, footer, browser title, Formations title and guide to v1.71.
- Browser test: 35 pages, 281 recipe previews, mobile portrait/landscape, navigation/search/number calculator/lab/merge and in-match isolation; no runtime errors observed. Standalone archive and deployment assets match exactly. Combat rules unchanged.
- Build enforces expected HTML SHA-256; deployment verification is separate.

## v1.70 — Formations recruitment coach audit

- Rank real purchase, replacement, rearrangement and selective split options by estimated army-power improvement and gold cost.
- Preview automatic fusion, warn about lost Grand Formations, account for sale proceeds and distinguish unaffordable recruits from immediate recommendations.
- Show alternative legal actions in the formation details dialog and feasible next-recruit goals when appropriate.
- Replace obsolete endgame rankings with current progression guidance. Combat balance unchanged.
- Deploy by applying the verified v1.70 text patch to the original v1.69 archive; resulting HTML and audio match the standalone v1.70 ZIP byte for byte.

## v1.69 — Initial GitHub game import

- Formations: primary attack budgets standardized at 150% / 300% / 450% for Normal / Gold / Platinum.
- Secondary attack budgets standardized at 250% / 500% / 750%, including the secondary ATK modifier and maximum native splash targets.
- Prior formation, population and evolution balance changes retained.
- Initial Cloudflare Workers website loaded successfully according to the owner.

## Future releases

Record the version, gameplay changes, balance tests, known issues and deployment status. Develop on `development`; merge validated changes into `main` for production deployment.


## v3.64 — Journey Reborn

See [release notes](RELEASE-3.64.md).


## v3.65 — Living Crossroads

See [release notes](RELEASE-3.65.md).


## v3.66 — Original black hub

See [release notes](RELEASE-3.66.md).
