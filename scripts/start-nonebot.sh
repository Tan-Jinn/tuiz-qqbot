#!/bin/bash
# 启动 NoneBot2 机器人服务（前台运行，适合调试）
set -e
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

generate_nonebot_env
cd "$NONEBOT_DIR"

echo "[NoneBot] 启动中 (端口: ${NONEBOT_PORT})..."
ENVIRONMENT=prod "$NONEBOT_DIR/.venv/bin/python" "$NONEBOT_DIR/bot.py"
