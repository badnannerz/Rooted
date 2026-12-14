# Deployment

ROOTED v1.70 is built from the v1.69 base `rooted.zip` plus the committed `coach170.js` upgrade and `build170.py`. The base archive is intentionally unchanged. The build reproduces the standalone v1.70 distribution assets.

## Cloudflare Workers Builds

Worker: `rooted`. Public URL: https://rooted.sjanke1108.workers.dev/

- GitHub repository: `badnannerz/Rooted`
- Production branch: `main`
- Root directory: repository root (default)
- Dashboard build command: `python3 -m zipfile -e rooted.zip dist` (or leave blank)
- Deploy command: `npx wrangler deploy`

The committed `wrangler.jsonc` runs `python3 build170.py dist rooted.zip` as its custom build command, extracting and upgrading the game before static assets deploy. No Worker script is required. No dashboard change is expected.

## Subsequent releases

1. Bring `development` up to date with `main`.
2. Commit a tested source patch or replace the base archive with a validated full release. When replacing the base archive, update or remove the version-specific patch and custom build command together.
3. Update `CHANGELOG.md` and the in-game version.
4. Review and promote validated changes to `main`.
5. Verify Workers Builds and the public site.

Git history preserves prior versions. Keep previous successful deployments for rollback. Never commit credentials or private player data.
