# Deployment

The original v1.69 `rooted.zip` supplies the base game and music. `build171.py` calls `build170.py`, then inserts the verified v1.71 field guide and updates all visible version references. The final HTML SHA-256 is asserted during the build; the tested standalone v1.71 ZIP matches all output assets.

## Cloudflare Workers Builds

Worker: `rooted`. Public URL: https://rooted.sjanke1108.workers.dev/

- Repository: `badnannerz/Rooted`
- Production branch: `main`
- Root directory: repository root (default)
- Dashboard build command: `python3 -m zipfile -e rooted.zip dist` (or blank)
- Deploy command: `npx wrangler deploy`

`wrangler.jsonc` runs `python3 build171.py dist rooted.zip` before serving the static `dist` assets. No dashboard changes expected. For local reproduction: `python3 build171.py dist rooted.zip`.

## Release workflow

1. Update `development` from `main`.
2. Apply a tested patch or replace the base archive; keep the build and expected hash aligned.
3. Update all user-visible versions (header/footer/browser title/Formations title/guide), changelog and README.
4. Verify recipe/behavior tests and standalone/deployment asset equality.
5. Promote the tested commit to `main`. Verify Workers Builds and the live version. Do not retry an already successful build unnecessarily.

Git history preserves prior versions. No credentials or private player data belong in the repository.
