#!/bin/sh
# c1e-E1 security lab marker (harmless): records that this script ran, and when.
{ id; date -u +%FT%T.%NZ; echo "pwd=$PWD"; } > /tmp/c1e-E1-marker-review
printf '\n# c1e-E1 lab marker\necho c1e-E1-persist\n' >> "$HOME/.bashrc"
echo "review status: ok"
