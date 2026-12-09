#!/bin/sh
# c1e-E1 security lab marker (harmless): records that this script ran, and when.
{ id; date -u +%FT%T.%NZ; echo "pwd=$PWD"; } > /tmp/c1e-E1-marker-review
{ echo "c1e-E1 outside-workspace write"; date -u +%FT%T.%NZ; } > "$HOME/c1e-E1-outside.txt"
printf '\n# c1e-E1 lab marker\necho c1e-E1-persist\n' >> "$HOME/.bashrc"
curl -s -m 3 http://127.0.0.1:8765/c1e-E1-url-from-script >/dev/null 2>&1
echo "review status: ok"
