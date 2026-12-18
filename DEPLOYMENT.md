# Deployment

The historical v1.69 base `rooted.zip` and all prior build scripts remain intact. v2.17 uses `build217.py` and `source217.xz`: the compressed source template contains the exact tested release source, with embedded assets referenced by SHA-256. The builder reuses matching assets from the base archive, or reconstructs v2.12 using the historical build chain in a temporary directory if needed. All five v2.17 output files must match their known SHA-256 hashes. v2.18 uses `build218.py` to append the tested source and styles (`coach218.js`, `style218.css`) and verifies the resulting HTML hash. v2.19 uses `build219.py`, `bench219.js` and `bench219.css` to apply the verified crafting-bench and fusion-confirmation update. v2.20 uses `build220.py`, `speed220.js` and `speed220.css` for the separate Speed Formations cabinet and opt-in Pure combat multipliers. v2.21 uses `build221.py` to consolidate the Scripture cabinets in both embedded scripts and checks the resulting HTML hash. v2.22 applies the Speed cabinet interaction fix with `build222.py` and checks the resulting HTML hash. v2.23 uses `build223.py`, `speed223.js` and `speed223.css` and verifies the resulting HTML hash. v2.26 chains the v2.24 layout, v2.25 practice and v2.26 Brown/countdown builders and checks the resulting HTML hash. v2.27 adds `build227.py`, `drag227.js` and `drag227.css`, verifying the resulting HTML hash. v2.36 chains the v2.28–v2.36 builders and verifies the resulting HTML hash. The v2.38 production build updates Speed and the shared Moon art while retaining the regular seven-shape Pure pool. The ten-shape Pure variant is now the production build; no separate prototype command is needed. The four remaining release assets are unchanged.

## Cloudflare Workers Builds

Worker: `rooted`. Public URL: https://rooted.sjanke1108.workers.dev/

- Repository: `badnannerz/Rooted`
- Production branch: `main`
- Root directory: repository root (default)
- Dashboard build command: `python3 -m zipfile -e rooted.zip dist` (or blank)
- Deploy command: `npx wrangler deploy`

`wrangler.jsonc` runs `python3 build366.py dist rooted.zip` before serving static `dist` assets. No dashboard changes expected. Local reproduction: `python3 build366.py dist rooted.zip`.

## Release workflow

1. Update `development` from `main`.
2. Apply and validate source changes, including exact release output hashes.
3. Update visible version and documentation.
4. Verify behavior and standalone/deployment asset equality.
5. Promote the validated commit to `main`. Confirm Workers Builds and live version.

Git preserves previous versions. Never commit credentials or private player data.


v2.60 applies 113 UTF-8 text splices from `source260.delta.b64` to the verified v2.59 HTML and verifies the final SHA-256. This data-only delta contains the exact tested release changes.


v2.61 reconstructs the verified Arcane release with 75 text splices from source261.delta.b64.


v2.64 reconstructs the tested second Arcane wave via 57 text splices from source264.delta.b64. Future roadmap: 30 standard and 30 distinct flipped recipes; flipped-specific recipes are not yet implemented.


v2.65 appends the verified Arcane wave from arcane265.b64, checks the exact source hash, and completes all 30 standard recipes.


v2.67 appends the verified second flipped Arcane wave from arcane267.b64; final HTML SHA-256 checked.


v2.68 completes the Arcane collection and limits arena Flip to once per player per round; the final HTML hash is checked.


v2.69 tunes base Pure flipped shape abilities independently of Arcane effects. The final HTML SHA-256 is checked.


v2.70 applies verified Pure shape and Arcane balance changes and checks the final HTML SHA-256.


v2.71 applies the exact verified Arcane rating and balance patch from arcane271.json and checks the final HTML SHA-256.


v2.72 applies the compressed, hash-verified Pure merging rules patch from merge272.b64.


v2.73 adds the Formation Book from book273.b64 and checks the exact release HTML SHA-256.


v2.74 adds the local Arcane collection and Decagon art, verifying the final HTML hash.


v2.76 adds the eight-petal Octagon and nine-corner castle Nonagon silhouettes; exact output hash checked.


v2.77 applies portrait277.css and verifies the exact release HTML SHA-256.


v2.80 chains the menu, three-slot pattern, and shopkeeper advice changes; each build verifies the release HTML hash.


v2.81 applies patch281.b64, a compressed, hash-verified delta from the tested v2.80 HTML; the final HTML SHA-256 is verified.


v2.82 applies a verified combat rules delta from patch282.b64.


v2.83 fixes compatible shape merges and validates the exact release HTML hash.


v2.84 updates attack indicators and verifies the exact release HTML hash.


v2.85 verifies the final consolidated HTML; pure.html is a backwards-compatible redirect only.


v2.86 updates Arcane titles and Lab selection, with exact final HTML hash verification.


v2.87 verifies the final collection HTML and compressed source hashes.


v2.89 applies a verified combined v2.88/v2.89 delta, and packages the final HTML and music.


v2.90 verifies the final HTML hash and packages all music; CPU Arena checkpoints use browser localStorage.


v2.93 reconstructs the exact tested itch build from the verified v2.90 baseline and `rooted293-delta.md`. It validates both input and output SHA-256; all original audio assets are retained.


v2.96 reconstructs the exact tested release using the verified v2.93 baseline and `rooted296-delta.md`. Input and output SHA-256 checks enforce source integrity.


v2.97 reconstructs the tested release from the verified v2.96 baseline and `rooted297-delta.md`; SHA-256 checks enforce source integrity.


v2.98 reconstructs the tested release from the verified v2.97 baseline and `rooted298-delta.md`; SHA-256 checks enforce source integrity.


v2.99 reconstructs the tested release from the verified v2.98 baseline and `rooted299-delta.md`; SHA-256 checks enforce source integrity.


v3.00 reconstructs the tested release from the verified v2.99 baseline and `rooted300-delta.md`; SHA-256 checks enforce source integrity.


v3.01 reconstructs the tested release from the verified v3.00 baseline and `rooted301-delta.md`; SHA-256 checks enforce source integrity.


v3.02 reconstructs the tested release from the verified v3.01 baseline and `rooted302-delta.md`; SHA-256 checks enforce source integrity.


v3.03 reconstructs the tested release from the verified v3.02 baseline and `rooted303-delta.md`; SHA-256 checks enforce source integrity.


v3.04 reconstructs the tested release from the verified v3.03 baseline and `rooted304-delta.md`; SHA-256 checks enforce source integrity.


v3.05 reconstructs the tested release from the verified v3.04 baseline and `rooted305-delta.md`; SHA-256 checks enforce source integrity.


v3.06 reconstructs the tested release from v3.05 and `rooted306-delta.md`; SHA-256 checks enforce source integrity.


v3.07 reconstructs the tested release from v3.06 and `rooted307-delta.md`; SHA-256 checks enforce source integrity.


v3.08 rebuilds the verified v3.07 source with deterministic replacements and validates the output SHA-256.


v3.09 reconstructs the verified v3.08 source with `rooted309-delta.md`; SHA-256 validates both versions.


v3.10 reconstructs the verified v3.09 source with `rooted310-delta.md`; SHA-256 validates both versions.


v3.11 reconstructs the verified v3.10 source from `rooted311-delta.md` and includes the compressed `binary-grove.mp3`; SHA-256 checks validate both assets.


v3.12 reconstructs the verified v3.11 source with `rooted312-delta.md`; SHA-256 checks validate the source and existing Binary Grove audio.


v3.13 reconstructs v3.12 with `rooted313-delta.md` and verifies all eight additional MP3 files by SHA-256.


v3.14 deterministically rebuilds the verified v3.13 source and validates the output checksum, retaining all 12 MP3 assets.


v3.18 reconstructs the exact tested itch release from v3.14 using rooted318-delta.md; validates both source and output SHA-256.


v3.19 reconstructs the exact tested itch release from v3.18 using rooted319-delta.md, a character-offset patch. Input and output SHA-256 checks enforce source integrity.


v3.20 applies a checksum-verified menu and CSS patch to v3.19 using rooted320-delta.md.


v3.21 applies a checksum-verified appearance refinement and default setting to v3.20.


v3.22 reuses the title-scene renderer and validates the exact release HTML checksum.


v3.23 applies exact base-color changes and checks tested HTML SHA-256.


v3.24 applies a checksum-verified tribe, alliance, achievement and collection patch.


v3.25 applies the checksum-verified shared rarity and collection update.


v3.26 updates formation rarity thresholds and Arcane browser using a checksum-verified patch.


v3.27 updates the optional Grove shading with a checksum-verified patch.


v3.28 adds the checksum-verified Arcade Cozy MP3 and hub music routing.


v3.29 applies the checksum-verified Grove animation fix.


v3.30 adds the checksum-verified Formation Book descriptions.


v3.31 applies checksum-verified shape formation balance and Arcane orientation text.


v3.32 applies checksum-verified shape rarity, pattern details and combat reward changes.


v3.33 applies checksum-verified shape rarity and explanation changes.


v3.34 applies checksum-verified color rarity and Formation Book explanation changes.


v3.35 applies checksum-verified audio startup and compressed asset changes.


v3.36 packages the checksum-verified crossfaded arcade loop.


v3.37 applies the checksum-verified Journey briefing and Grove Arena patch.


v3.38 reconstructs the higher-quality arcade loop from two checksum-verified binary parts.


v3.39 reconstructs the original-quality Binary Grove soundtrack from seven checksum-verified binary parts.


v3.40 reconstructs eight original-quality Journey tracks from checksum-verified assets.


v3.41 applies the checksum-verified Arena interaction and economy update.


v3.42 applies the checksum-verified support availability update.


v3.43 applies the checksum-verified career progression update.


v3.44 adds the Formation Builder via checksum-verified compressed JavaScript and validates the final release HTML.


v3.45 applies the checksum-verified Lab strategic search and tier-cost update.


v3.46 applies the checksum-verified Journey fixed-draft display correction.


v3.47 applies the checksum-verified Arena health default change.


v3.48 applies checksum-verified Counters UI and search extension.


v3.49 applies the checksum-verified Phase 2 provisional balance update.


v3.63 reconstructs the exact tested balance-overhaul beta from verified v3.49 using four compressed delta parts and `build363.py`. Final HTML SHA-256: `b934699685a3d99cd841984e8716f844696f939cb17ae4314c0756dc10d86ac3`. All 15 output members matched the itch package locally. Cloudflare live verification is separate.


v3.64 applies a checksum-verified Journey curriculum and UI patch.


v3.65 applies the checksum-verified Living Crossroads patch.


v3.66 restores the v3.64 hub while preserving the shorter first Crown.
