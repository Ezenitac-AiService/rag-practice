# Quickstart: Verify Sanitized History & Public GitHub Release

```bash
# 1. Verify .env is completely absent from git history & index, but exists locally
test -f .env && echo "Local .env intact"
test -z "$(git ls-files .env)" && echo ".env untracked"
test -z "$(git log --all --oneline -- .env)" && echo ".env purged from history"

# 2. Verify zero blobs > 100 MB in git history
uv run python -c "
import subprocess
out = subprocess.check_output(['git', 'rev-list', '--objects', '--all'], text=True)
# Check via git cat-file
" && git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '$1=="blob" && $3 > 104857600 {print; exit 1}'

# 3. Verify tests pass and public remote exists
uv run pytest -v
gh repo view Ezenitac-AiService/rag-practice --json url,visibility
```
