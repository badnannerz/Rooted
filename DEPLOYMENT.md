# Deployment

ROOTED is packaged in `rooted.zip` at the repository root. Cloudflare Workers serves the extracted static HTML and audio assets.

## Cloudflare Workers Builds

Worker: `rooted`. Expected public URL: https://rooted.sjanke1108.workers.dev/ (live deployment not yet verified).

Connect GitHub repository `badnannerz/Rooted` in the Worker Settings > Build section.

- Production branch: `main`
- Root directory: repository root (default)
- Build command: `python3 -m zipfile -e rooted.zip dist` (or leave blank to use the Wrangler custom build step)
- Deploy command: `npx wrangler deploy`

The committed `wrangler.jsonc` identifies the existing Worker, extracts the release and validates that `dist/index.html` exists, and serves `dist` as static assets. No Worker script is required.

## Subsequent releases

1. Bring `development` up to date with `main`.
2. Replace `rooted.zip` with the validated release archive; retain the stable filename.
3. Update `CHANGELOG.md` and the in-game version.
4. Open a pull request from `development` to `main`, review, and merge.
5. Verify the Workers Builds result and test the public site and music.

Git history preserves prior versions. Keep previous successful deployments for rollback. Never commit credentials or private player data.
