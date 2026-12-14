# Deployment

The full release is stored as `rooted.zip` at the repository root. The archive contains the playable index.html and music files. No manual extraction is needed for Git-based deployments.

## Cloudflare Pages

Create a Pages project using Git integration and authorize `badnannerz/Rooted`. Use:

- Production branch: `main`
- Framework preset: None
- Build command: `python3 -m zipfile -e rooted.zip dist`
- Build output directory: `dist`
- Root directory: repository root (default)

Enable development branch previews if desired. Verify the deployed game and music before announcing the site.

## Subsequent releases

1. Bring `development` up to date with `main`.
2. Replace `rooted.zip` with the validated release archive; retain the stable filename.
3. Update `CHANGELOG.md` and the in-game version.
4. Open a pull request from `development` to `main`, review, and merge.
5. Verify the Cloudflare production deployment.

Git history preserves prior versions. Keep previous successful deployments for rollback. Never commit credentials or private player data.
