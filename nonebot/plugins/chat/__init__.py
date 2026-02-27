"""
Chat 插件 - 智能对话功能

功能:
- 白名单权限控制
- AT 触发回复
- /echo - 回显消息（默认）
- /chat - 与大模型对话
- /role - 设置角色扮演
- /model - 切换模型
"""

from nonebot import logger

# 导入配置模块（触发配置加载）
from . import config

# 导入 LLM 模块
from . import llm

# 导入会话模块
from . import session

# 导入并注册指令
from .commands import echo, chat, role, model

# 导入消息处理器（注册 NoneBot matcher）
from . import handlers


# 插件加载时打印信息
logger.info("Chat plugin loaded")
logger.info("Available commands: /echo, /chat, /role, /model")