#!/usr/bin/env bash
# Sync Zito Agent Store docs → Documents mirror
set -euo pipefail

SOURCE="/Users/codesorbituser/Library/Application Support/Cursor/AgentStores/cursor_agent_stores/bc-afda9226-e8df-42af-82a6-46f63e33635c/files/docs/"
DEST="/Users/codesorbituser/Documents/projects/zito/docs/"

mkdir -p "$DEST"

echo "Syncing CSR/ from Agent Store → Documents mirror..."
rsync -a --delete "${SOURCE}CSR/" "${DEST}CSR/"

echo "Syncing DTD/ from Agent Store → Documents mirror..."
rsync -a --delete "${SOURCE}DTD/" "${DEST}DTD/"

echo "Synced:"
echo "  SOURCE: $SOURCE"
echo "  DEST:   $DEST"
echo "  folders: CSR/, DTD/"
echo "Done."
