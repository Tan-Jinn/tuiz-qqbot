#!/bin/bash
# ============================================================
# 一键部署脚本：更新依赖 + 重启服务
# 注意：代码更新请手动 git pull 或切换分支后再执行此脚本
# ============================================================
set -e
source "$(cd "$(dirname "$0")" && pwd)/_common.sh"

echo "=========================================="
echo "  QQ 机器人一键部署"
echo "=========================================="
echo ""

# 显示当前分支和提交
cd "$PROJECT_DIR"
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "unknown")
CURRENT_COMMIT=$(git rev-parse --short HEAD 2>/dev/null || echo "unknown")
echo "当前分支: $CURRENT_BRANCH ($CURRENT_COMMIT)"
echo ""

# ---- 1. 停止服务 ----
echo "[1/3] 停止服务..."
"$SCRIPT_DIR/stop-all.sh"

# ---- 2. 更新 Python 依赖 ----
echo ""
echo "[2/3] 更新 Python 依赖..."
cd "$NONEBOT_DIR"
if [ -f "pyproject.toml" ]; then
    "$NONEBOT_DIR/.venv/bin/pip" install -e . -q
    echo "  依赖已更新"
else
    echo "  [警告] pyproject.toml 不存在，跳过依赖更新"
fi

# ---- 3. 启动服务 ----
echo ""
echo "[3/3] 启动服务..."
"$SCRIPT_DIR/start-all.sh"

echo ""
echo "=========================================="
echo "  部署完成！"
echo "=========================================="