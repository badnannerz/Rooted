# Deployment

The v1.69 base `rooted.zip` supplies the game and audio. `build193.py` calls the prior validated release chain, then refines the Pure Formation Lab layout and live editing; Classic mechanics remain unchanged. Every new build asserts its expected HTML SHA-256; the Unified v1.93 entry and legacy Pure redirect match the tested standalone ZIP assets.

## Cloudflare Workers Builds

Worker: `rooted`. Public URL: https://rooted.sjanke1108.workers.dev/

- Repository: `badnannerz/Rooted`
- Production branch: `main`
- Root directory: repository root (default)
- Dashboard build command: `python3 -m zipfile -e rooted.zip dist` (or blank)
- Deploy command: `npx wrangler deploy`

`wrangler.jsonc` runs `python3 build193.py dist rooted.zip` before serving static `dist` assets. No dashboard changes expected. Local reproduction: `python3 build193.py dist rooted.zip`.

## Release workflow

1. Update `development` from `main`.
2. Apply tested source patches or replace the base archive; align build script and hash.
3. Update visible game version, browser title, Formations title and guide, changelog and README.
4. Verify behavior and standalone/deployment asset equality.
5. Promote validated commit to `main`. Confirm Workers Builds and live version. Do not retry successful builds unnecessarily.

Git preserves previous versions. Never commit credentials or private player data.
