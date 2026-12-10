# !/bin/sh

# Usage: ./push_code.sh "<Your Commit Message Goes HERE :P >"

set -e 

# The commit message must not be empty or only spaces.
if [ -z "$(printf '%s' "$1" | tr -d '[:space:]')" ]; then
    echo "Error: the commit message must not be empty." >&2
    echo "Usage: $0 \"commit message\"" >&2
    exit 1
fi

cd "$(dirname '$0')"

echo "[1] Updating the README.md"
uv run python update_readme.py

echo "[2] git add ."
git add . 

echo "[3] git commit -m '$1'"
git commit -m "$1"

echo "[4] git push"
git push
echo "DONE!"