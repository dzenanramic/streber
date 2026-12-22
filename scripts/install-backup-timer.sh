#!/usr/bin/env bash
# Run scripts/backup.sh once a day (systemd user timer). A day missed because
# the computer was off is made up at the next start.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
UNIT_DIR="$HOME/.config/systemd/user"
mkdir -p "$UNIT_DIR"

cat > "$UNIT_DIR/streber-backup.service" <<UNIT
[Unit]
Description=Streber database backup

[Service]
Type=oneshot
ExecStart="$ROOT_DIR/scripts/backup.sh"
Restart=on-failure
RestartSec=15min
UNIT

cat > "$UNIT_DIR/streber-backup.timer" <<UNIT
[Unit]
Description=Daily Streber database backup

[Timer]
OnCalendar=daily
Persistent=true

[Install]
WantedBy=timers.target
UNIT

systemctl --user daemon-reload
systemctl --user enable --now streber-backup.timer
systemctl --user list-timers streber-backup.timer --no-pager
