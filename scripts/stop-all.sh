#!/bin/bash
# 一键停止所有服务
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

stop_process() {
    local name="$1"
    local pid_file="$2"

    if [ ! -f "$pid_file" ]; then
        echo "[$name] PID 文件不存在，跳过"
        return
    fi

    local pid
    pid=$(cat "$pid_file")

    if kill -0 "$pid" 2>/dev/null; then
        echo "[$name] 正在停止 (PID: $pid)..."
        kill "$pid" 2>/dev/null
        sleep 2
        if kill -0 "$pid" 2>/dev/null; then
            echo "[$name] 强制终止..."
            kill -9 "$pid" 2>/dev/null
        fi
        echo "[$name] 已停止"
    else
        echo "[$name] 进程不存在 (PID: $pid)"
    fi
    rm -f "$pid_file"
}

# 先停 NapCat，再停 NoneBot（反向顺序）
stop_process "NapCat" "$NAPCAT_PID_FILE"
stop_process "NoneBot" "$NONEBOT_PID_FILE"

# 清理可能残留的相关进程
pkill -f "qq.*no-sandbox" 2>/dev/null || true
pkill -f "xvfb-run.*qq" 2>/dev/null || true

echo ""
echo "=== 所有服务已停止 ==="
