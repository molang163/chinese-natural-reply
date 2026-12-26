#!/bin/bash
# 每天凌晨三点跑，见 crontab.txt
cd "$(dirname "$0")"
tar czf "backups/notes-$(date +%F).tar.gz" notes/*.md 2>/dev/null
find backups -name 'notes-*.tar.gz' -mtime +7 -delete
echo "$(date '+%F %T') 备份完成" >> backup.log
