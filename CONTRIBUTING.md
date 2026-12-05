# Team collaboration

## Sync (Windows CMD)
```cmd
git lfs install
git switch main
git pull --ff-only origin main
git lfs pull
git status
```
If local changes exist, commit them on your own branch before syncing. Do not reset or force-push shared history.

## DS1 handoff
```cmd
git switch -c research/ds1-sync
REM Copy approved DS1 files into research\DS1\ subfolders
git add research/DS1
git status
git lfs ls-files
git commit -m "research(ds1): add versioned experiment evidence"
git push -u origin research/ds1-sync
```
Open a pull request to main; teammate reviews evidence and paths. Use new branch names for later batches. Do not merge unreviewed raw participant data or restricted archives.

## Run checklist
Record dataset/source version, SHA-256, run ID, notebook version, code commit, actual environment, seed, trial/subject split, exclusions, metric definitions, output paths, failures and review status. Store original run evidence unchanged. Use a new run ID on rerun. Never infer DS1 results from DS2.

## Storage
ZIP files use existing Git LFS rules. Check quota and authorization; large/full outputs may instead live in restricted external storage, referenced by checksum and access-controlled location. Do not put secret links in this public repo. Review notebook outputs as well as source. Git ignore is not a privacy guarantee. Never commit identifiable/participant data or credentials. Excel: one editor at a time; version and review changes.

## PR checklist
- [ ] Correct dataset folder and version
- [ ] No participant data, credentials, restricted material
- [ ] Source/license checked
- [ ] Split and provenance documented
- [ ] Metrics and limitations documented
- [ ] LFS pointers/checksums checked where applicable
- [ ] Shared decisions/log updated only when evidence supports change
