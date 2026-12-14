# Deployment

The v1.69 base `rooted.zip` supplies the game and audio. `build183.py` calls the prior validated release chain, then adds selectable combat modes and reserve slots while retaining the seven-slot construction board. Every new build asserts its expected HTML SHA-256; the v1.83 output matches the tested standalone ZIP assets.

## Cloudflare Workers Builds

Worker: `rooted`. Public URL: https://rooted.sjanke1108.workers.dev/

- Repository: `badnannerz/Rooted`
- Production branch: `main`
- Root directory: repository root (default)
- Dashboard build command: `python3 -m zipfile -e rooted.zip dist` (or blank)
- Deploy command: `npx wrangler deploy`

`wrangler.jsonc` runs `python3 build183.py dist rooted.zip` before serving static `dist` assets. No dashboard changes expected. Local reproduction: `python3 build183.py dist rooted.zip`.

## Release workflow

1. Update `development` from `main`.
2. Apply tested source patches or replace the base archive; align build script and hash.
3. Update visible game version, browser title, Formations title and guide, changelog and README.
4. Verify behavior and standalone/deployment asset equality.
5. Promote validated commit to `main`. Confirm Workers Builds and live version. Do not retry successful builds unnecessarily.

Git preserves previous versions. Never commit credentials or private player data.
