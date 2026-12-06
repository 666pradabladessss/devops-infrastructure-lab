#!/bin/bash
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1
BACKUP_DIR="backups"
TIMESTAMP=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_FILE="${BACKUP_DIR}/appdb_${TIMESTAMP}.dump"
mkdir -p "$BACKUP_DIR" || exit
TEMP_FILE="$BACKUP_FILE.tmp"
docker compose exec -T postgres pg_dump -U appuser -Fc appdb > "$TEMP_FILE"
if [ $? -eq 0 ]; then
    if mv "$TEMP_FILE" "$BACKUP_FILE"; then
        echo "Backup successful"
    else
        rm -f "$TEMP_FILE"
        echo "Backup rename failed"
        exit 1
    fi
else
    rm -f "$TEMP_FILE"
    echo "Backup failed"
    exit 1
fi
find "$BACKUP_DIR" -type f -name "appdb_*.dump" -mtime +6 -delete
