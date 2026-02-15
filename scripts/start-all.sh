#!/bin/bash
# 一键启动所有服务：先启动 NoneBot（监听端口），再启动 NapCat（连接端口）
set -e
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

# ---- 启动 NoneBot（后台） ----
echo "[1/2] 启动 NoneBot..."
generate_nonebot_env
cd "$NONEBOT_DIR"
mkdir -p "$PROJECT_DIR/data"
ENVIRONMENT=prod nohup "$NONEBOT_DIR/.venv/bin/python" "$NONEBOT_DIR/bot.py" \
    > "$PROJECT_DIR/data/nonebot_stdout.log" 2>&1 &
NONEBOT_PID=$!
echo $NONEBOT_PID > "$NONEBOT_PID_FILE"
echo "  NoneBot 已启动 (PID: $NONEBOT_PID)"

# 等待 NoneBot 端口就绪
echo "  等待 NoneBot 端口 ${NONEBOT_PORT} 就绪..."
for i in $(seq 1 30); do
    if ss -tlnp 2>/dev/null | grep -q ":${NONEBOT_PORT}"; then
        echo "  端口 ${NONEBOT_PORT} 已就绪"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "  [警告] 等待超时，端口 ${NONEBOT_PORT} 未就绪"
    fi
    sleep 1
done

# ---- 启动 NapCat（后台） ----
echo "[2/2] 启动 NapCat..."
mkdir -p "$NAPCAT_DIR/run" "$NAPCAT_DIR/log"
nohup xvfb-run -a "$QQ_EXECUTABLE" --no-sandbox -q "$QQ_ACCOUNT" \
    > "$NAPCAT_DIR/log/napcat_stdout.log" 2>&1 &
NAPCAT_PID=$!
echo $NAPCAT_PID > "$NAPCAT_PID_FILE"
echo "  NapCat 已启动 (PID: $NAPCAT_PID)"

echo ""
echo "=== 所有服务已启动 ==="
echo "  NoneBot PID: $NONEBOT_PID  (日志: data/nonebot_stdout.log)"
echo "  NapCat  PID: $NAPCAT_PID  (日志: napcat/log/napcat_stdout.log)"
echo "  使用 scripts/status.sh 查看状态"
echo "  使用 scripts/stop-all.sh 停止服务"
