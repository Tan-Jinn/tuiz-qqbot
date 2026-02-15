#!/bin/bash
# ============================================================
# 公共函数和配置加载
# 所有管理脚本通过 source 引用本文件
# ============================================================

# 项目路径
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
NONEBOT_DIR="$PROJECT_DIR/nonebot"
NAPCAT_DIR="$PROJECT_DIR/napcat"

# 加载 .env 配置
ENV_FILE="$PROJECT_DIR/.env"
if [ ! -f "$ENV_FILE" ]; then
    echo "[错误] 配置文件 .env 不存在！"
    echo "  请先复制模板并填入配置："
    echo "  cp .env.example .env"
    exit 1
fi

# 读取 .env（跳过注释和空行）
set -a
source <(grep -v '^\s*#' "$ENV_FILE" | grep -v '^\s*$')
set +a

# 路径变量
QQ_EXECUTABLE="$NAPCAT_DIR/opt/QQ/qq"
NAPCAT_PID_FILE="$NAPCAT_DIR/run/napcat.pid"
NONEBOT_PID_FILE="$PROJECT_DIR/data/nonebot.pid"

# ---- 自动生成 nonebot/.env.prod ----
# 根据项目 .env 中的值生成 NoneBot 所需的配置文件
# 这样只需维护一份 .env，NoneBot 的配置会自动同步
generate_nonebot_env() {
    cat > "$NONEBOT_DIR/.env.prod" <<EOF
# !! 本文件由 scripts/_common.sh 自动生成，请勿手动编辑 !!
# !! 修改配置请编辑项目根目录的 .env 文件 !!
ENVIRONMENT=prod

HOST=${NONEBOT_HOST}
PORT=${NONEBOT_PORT}

ONEBOT_ACCESS_TOKEN=${ONEBOT_ACCESS_TOKEN}
EOF
}
