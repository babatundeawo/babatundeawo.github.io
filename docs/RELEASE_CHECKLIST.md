# Release checklist

1. Edit sources, run `python3 scripts/generate.py`, commit the pages.
2. Open a pull request; wait for checks and read the live link lines in the log.
3. Backup: note the current `main` commit.
4. Merge. Merging publishes the site.
5. Confirm the "Deploy site" run succeeded and open the home and projects pages.
6. Roll back: revert the merge commit (`git revert -m 1 <commit>`) and push.
