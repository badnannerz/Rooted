# Deployment

## First import

Extract ROOTED v1.69 and upload the four original files to the repository root on `main`: `index.html`, `formations-theme.mp3`, `blade-step-theme.mp3`, and `banana-blitz-theme.mp3`. Do not upload the ZIP in place of its contents. Keep filenames unchanged. Initial import is pending.

## Cloudflare Pages

Create a Pages project using Git integration and authorize the `badnannerz/Rooted` repository. Select `main` as production branch, no framework preset, build command `exit 0`, and build output directory `.` (repository root). Deploy after the game files are imported. Enable branch previews for `development` if desired.

## Subsequent releases

1. Bring `development` up to date with `main`.
2. Make gameplay changes, update the in-game version, and validate the game.
3. Update `CHANGELOG.md` with release notes and known limitations.
4. Open a pull request from `development` to `main`, review, and merge.
5. Verify the Cloudflare production deployment and game functionality.

Keep the previous successful deployment available for rollback. The public repository contains browser-delivered code and assets; never commit credentials, API secrets, or private player data.
