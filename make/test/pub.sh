#!/bin/bash
# pub.sh "message" -> copies site/ into the repository and pushes
R=/home/claude/six-passengers; cd $R || exit 1
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .nojekyll -exec rm -rf {} +
cp -r /home/claude/six/site/. $R/; git add -A; git commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>"; git push origin main 2>&1 | tail -1; git log --oneline | head -1
