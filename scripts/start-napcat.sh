#!/bin/bash
# 启动 NapCat (QQ 客户端)
set -e
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

if [ -f "$NAPCAT_PID_FILE" ] && kill -0 "$(cat "$NAPCAT_PID_FILE")" 2>/dev/null; then
    echo "[NapCat] 已在运行中 (PID: $(cat "$NAPCAT_PID_FILE"))"
    exit 0
fi

echo "[NapCat] 启动中 (QQ: ${QQ_ACCOUNT})..."
mkdir -p "$NAPCAT_DIR/run" "$NAPCAT_DIR/log"
nohup xvfb-run -a "$QQ_EXECUTABLE" --no-sandbox -q "$QQ_ACCOUNT" \
    > "$NAPCAT_DIR/log/napcat_stdout.log" 2>&1 &
echo $! > "$NAPCAT_PID_FILE"
echo "[NapCat] 已启动 (PID: $!)"
