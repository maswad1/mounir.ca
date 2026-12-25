# Mounir.ca — GitHub to Google Drive backup

## Status: NOT ACTIVE until configured, merged and tested

The workflow in `.github/workflows/backup-to-google-drive.yml` creates a full **Git mirror** of `maswad1/mounir.ca` (all branches, tags and commit history), compresses it, and uploads a timestamped archive to the existing Google Drive `github-backups` folder. It runs daily at **06:17 UTC** and supports manual runs. Each archive is independent. No automatic deletion is enabled.

### One-time authorization required from Mounir

1. On a trusted computer with [rclone](https://rclone.org/drive/) installed, run `rclone config` to authorize **your own Google Drive** as a remote named `gdrive`. Choose the Google Drive OAuth login flow; do not send your token in chat.
2. Find the `token` JSON for that remote in your local rclone configuration. In GitHub repository **Settings → Secrets and variables → Actions → Secrets**, create `GDRIVE_RCLONE_TOKEN` and paste the token JSON. This credential gives Drive access: keep it private and rotate/revoke if exposed. A dedicated restricted OAuth setup is preferable.
3. In **Settings → Secrets and variables → Actions → Variables**, create `GDRIVE_BACKUP_FOLDER_ID` with the ID of your existing `github-backups` folder (not the folder URL).
4. Review and merge the backup pull request. GitHub scheduled workflows run from the default branch only.
5. Open **Actions → Backup repository to Google Drive → Run workflow**. Confirm it succeeds and verify a timestamped `mounir-ca-git-mirror-*.tar.gz` appears in the intended Drive folder. Until that test passes, do not consider backups operational.

### Restore

Download one archive, extract it, then `git clone repo.git recovered-mounir-ca`. The mirror includes Git repository content/history, **not** GitHub issues, PR discussions, repository settings, GitHub Actions secrets, external Google Drive originals, or third-party services.

### Security and operational notes

- This workflow does **not** automatically configure Drive OAuth, grant GitHub access, or set GitHub secrets.
- GitHub Actions may pause scheduled workflows for inactive repositories. Check Actions history periodically.
- The OAuth token must contain a valid refresh token and be maintained if access is revoked. Don't put tokens in source files.
- Backup archives accumulate; decide a retention policy later, after successful tests.
- Existing Google Drive files are not modified or deleted by this workflow.
