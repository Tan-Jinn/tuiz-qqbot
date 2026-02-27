# QQ 机器人项目

基于 **NapCat** + **NoneBot2** 的 QQ 机器人，使用 OneBot V11 协议通信。

## 项目结构

```
qqbot-project/
├── .env                          # 统一配置文件（敏感信息，不入库）
├── .env.example                  # 配置模板（入库，供参考）
├── .gitignore
├── README.md
│
├── scripts/                      # 管理脚本
│   ├── _common.sh                # 公共函数（加载 .env、路径定义）
│   ├── start-all.sh              # 一键启动
│   ├── stop-all.sh               # 一键停止
│   ├── start-nonebot.sh          # 单独启动 NoneBot（前台，适合调试）
│   ├── start-napcat.sh           # 单独启动 NapCat
│   └── status.sh                 # 查看服务状态
│
├── nonebot/                      # NoneBot2 机器人
│   ├── bot.py                    # 入口文件
│   ├── plugins/                  # 插件目录
│   │   └── chat/                 # 智能对话插件
│   ├── .env.prod                 # NoneBot 运行时配置（自动生成，不入库）
│   ├── pyproject.toml            # 项目依赖
│   └── .venv/                    # Python 虚拟环境
│
├── napcat/                       # NapCat QQ 客户端
│   ├── opt/QQ/                   # QQ 主程序
│   ├── log/                      # 运行日志
│   └── run/                      # PID 文件
│
├── config/                       # 配置快捷入口
│   └── napcat -> (软链接)        # 指向 NapCat 深层配置目录
│
└── data/                         # 数据目录（日志、数据库）
```

## 首次部署

### 1. 克隆项目

```bash
git clone <仓库地址> qqbot-project
cd qqbot-project
```

### 2. 创建配置文件

```bash
cp .env.example .env
```

编辑 `.env` 填入真实值：

```bash
# ---- QQ 账号 ----
QQ_ACCOUNT=你的QQ号

# ---- OneBot 通信配置 ----
NONEBOT_HOST=0.0.0.0
NONEBOT_PORT=8080
ONEBOT_ACCESS_TOKEN=你的通信密钥

# ---- NapCat WebUI ----
NAPCAT_WEBUI_PORT=6099
NAPCAT_WEBUI_TOKEN=你的WebUI密钥

# ---- 权限配置 ----
# 允许触发机器人的QQ号，多个用逗号分隔
ALLOWED_USERS=你的QQ号

# ---- OpenAI 配置 ----
OPENAI_API_KEY=sk-xxx
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_DEFAULT_MODEL=gpt-3.5-turbo
```

> 生成随机 token: `python3 -c "import secrets; print(secrets.token_hex(20))"`

### 3. 安装 NapCat

使用 TUI 安装脚本部署 NapCat 到 `napcat/` 目录。

### 4. 配置 NapCat

编辑 `config/napcat/onebot11_<QQ号>.json`，确保：
- WebSocket 客户端的 `url` 指向 `ws://127.0.0.1:<NONEBOT_PORT>/onebot/v11/ws`
- `token` 与 `.env` 中的 `ONEBOT_ACCESS_TOKEN` 一致

### 5. 安装 Python 依赖

```bash
cd nonebot
python3 -m venv .venv
.venv/bin/pip install -e .
cd ..
```

### 6. 启动服务

```bash
scripts/start-all.sh
```

## 日常使用

### 一键部署

更新代码后一键部署（停止服务 → 更新依赖 → 启动服务）：

```bash
scripts/deploy.sh
```

> 注意：此脚本不会自动拉取代码。请先手动 `git pull` 或切换分支后再执行。

### 一键启停

```bash
scripts/start-all.sh    # 启动（先 NoneBot 后 NapCat）
scripts/stop-all.sh     # 停止
scripts/status.sh       # 查看状态
```

### 调试模式

```bash
# 前台运行 NoneBot，实时查看日志
scripts/start-nonebot.sh
```

### 查看日志

```bash
tail -f data/nonebot_stdout.log         # NoneBot 日志
tail -f napcat/log/napcat_stdout.log    # NapCat 日志
```

## 配置管理

### 配置文件说明

| 文件 | 入库 | 说明 |
|------|------|------|
| `.env` | 否 | **唯一需要维护的配置文件**，含所有敏感参数 |
| `.env.example` | 是 | 配置模板，不含真实值 |
| `nonebot/.env.prod` | 否 | 由启动脚本自动从 `.env` 生成 |
| `config/napcat/*.json` | 否 | NapCat 配置文件，含 token |

### 配置变更流程

修改配置只需编辑 `.env` 文件，然后重启服务：

```bash
scripts/stop-all.sh
# 编辑 .env ...
scripts/start-all.sh
```

> `nonebot/.env.prod` 会在每次启动时自动从 `.env` 重新生成，无需手动维护。

### NapCat 配置

NapCat 的 OneBot11 配置需要单独维护（格式为 JSON，无法自动生成）：

```bash
# 通过软链接快速编辑
vim config/napcat/onebot11_<QQ号>.json
```

关键字段需要与 `.env` 保持一致：
- `token` = `ONEBOT_ACCESS_TOKEN`
- `port` = `NONEBOT_PORT`

## 通信架构

```
QQ 消息 → NapCat(QQ客户端) → 反向WebSocket → NoneBot2(:8080)
                                                    ↓
                                              插件处理消息
                                                    ↓
QQ 回复 ← NapCat(QQ客户端) ← WebSocket响应 ← NoneBot2
```

## 插件管理

### 已安装插件

| 插件 | 说明 |
|------|------|
| `chat` | 智能对话插件，支持白名单权限、AT 触发、大模型对话 |
| `nonebot-plugin-status` | 机器人运行状态查询 |

### Chat 插件功能

智能对话插件提供以下功能：

| 指令 | 格式 | 功能 |
|------|------|------|
| `/chat` | `/chat 你好` | 与大模型对话 |
| `/role` | `/role 猫娘` | 设置角色扮演模式 |
| `/model` | `/model gpt-4` | 切换使用的模型 |
| 无指令 | `@机器人 你好` | 默认对话（等同于 /chat） |

**权限控制**：只有在 `ALLOWED_USERS` 白名单中的用户 AT 机器人才会收到回复。

**角色扮演**：使用 `/role <角色描述>` 设置后，后续对话会自动带入角色设定。使用 `/role clear` 清除。

### 添加本地插件

在 `nonebot/plugins/` 下创建插件目录：

```python
# nonebot/plugins/my_plugin/__init__.py
from nonebot import on_keyword
from nonebot.adapters.onebot.v11 import MessageEvent

hello = on_keyword({"你好"}, priority=5, block=True)

@hello.handle()
async def _(event: MessageEvent):
    await hello.finish(f"你好呀，{event.get_user_id()}！")
```

### 安装第三方插件

```bash
cd nonebot && .venv/bin/pip install nonebot-plugin-xxx
```

## 安全注意事项

1. **`.env` 文件**包含所有敏感信息（QQ 号、通信 token），**绝对不要提交到 Git**
2. **首次部署**时从 `.env.example` 复制创建 `.env`
3. **`ONEBOT_ACCESS_TOKEN`** 建议使用随机生成的强密钥
4. **NapCat 配置文件**（`config/napcat/` 下）也包含 token，已被 `.gitignore` 排除
5. **`nonebot/.env.prod`** 由启动脚本自动生成，已被 `.gitignore` 排除
6. **如果发现 token 泄露**，立即更新 `.env` 中的 `ONEBOT_ACCESS_TOKEN`，同步更新 `config/napcat/onebot11_<QQ号>.json`，然后重启服务

### Git 安全检查清单

推送前确认以下文件不在 `git status` 中：

```bash
git status --short
# 不应出现:
#   .env
#   nonebot/.env.prod
#   config/napcat/
```

## 常见问题

| 问题 | 排查方法 |
|------|----------|
| 启动报 `.env 不存在` | `cp .env.example .env` 并填入配置 |
| 插件加载失败 | 检查 `nonebot/plugins/` 下目录结构和 `__init__.py` |
| WebSocket 连接失败 | 确认 `.env` 和 NapCat 配置中的 token、端口一致 |
| 端口被占用 | `scripts/stop-all.sh` 或 `ss -tlnp \| grep 8080` |
| NapCat 启动失败 | 检查 `napcat/log/napcat_stdout.log` |

## 依赖版本

| 依赖 | 版本 |
|------|------|
| nonebot2 | >= 2.4.4 |
| nonebot-adapter-onebot | >= 2.4.6 |
| nonebot-plugin-status | >= 0.9.0 |
| openai | >= 1.0.0 |
| NapCat | 4.17.5 |
| Python | >= 3.10 |

## 参考文档

- [NoneBot2 官方文档](https://nonebot.dev/)
- [NapCat 文档](https://napneko.github.io/zh-CN/)
- [OneBot V11 协议](https://11.onebot.dev/)
