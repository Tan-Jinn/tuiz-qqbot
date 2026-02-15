#!/bin/bash
# 查看所有服务运行状态
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

check_process() {
    local name="$1"
    local pid_file="$2"

    if [ ! -f "$pid_file" ]; then
        echo "  [$name] 未运行 (无 PID 文件)"
        return
    fi

    local pid
    pid=$(cat "$pid_file")

    if kill -0 "$pid" 2>/dev/null; then
        echo "  [$name] 运行中 (PID: $pid)"
    else
        echo "  [$name] 已停止 (PID 文件残留: $pid)"
    fi
}

echo "=== 配置信息 ==="
echo "  QQ 账号:       ${QQ_ACCOUNT}"
echo "  NoneBot 端口:  ${NONEBOT_PORT}"
echo "  WebUI 端口:    ${NAPCAT_WEBUI_PORT}"
echo ""

echo "=== 服务状态 ==="
check_process "NoneBot" "$NONEBOT_PID_FILE"
check_process "NapCat " "$NAPCAT_PID_FILE"

echo ""
echo "=== 端口监听 ==="
echo "  ${NONEBOT_PORT} (NoneBot):"
ss -tlnp 2>/dev/null | grep ":${NONEBOT_PORT}" | sed 's/^/    /' || echo "    未监听"
echo "  ${NAPCAT_WEBUI_PORT} (NapCat WebUI):"
ss -tlnp 2>/dev/null | grep ":${NAPCAT_WEBUI_PORT}" | sed 's/^/    /' || echo "    未监听"

echo ""
echo "=== 进程列表 ==="
ps aux | grep -E "bot\.py|qq.*no-sandbox" | grep -v grep | sed 's/^/  /' || echo "  无相关进程"
