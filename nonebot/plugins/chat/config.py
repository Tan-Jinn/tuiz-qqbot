"""配置管理模块"""

import os
from typing import Set, Optional
from pydantic import BaseModel
from nonebot import get_driver


class ChatConfig(BaseModel):
    """聊天插件配置"""
    # 权限配置
    allowed_users: Set[int] = set()

    # OpenAI 配置
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_default_model: str = "gpt-3.5-turbo"

    class Config:
        extra = "ignore"


def parse_allowed_users(value: str) -> Set[int]:
    """解析白名单用户列表"""
    if not value:
        return set()
    users = set()
    for item in value.split(","):
        item = item.strip()
        if item:
            try:
                users.add(int(item))
            except ValueError:
                pass
    return users


def load_config() -> ChatConfig:
    """从环境变量加载配置"""
    # 获取环境变量
    env = get_driver().env

    # 解析白名单用户
    allowed_users = parse_allowed_users(os.getenv("ALLOWED_USERS", ""))

    # OpenAI 配置
    openai_api_key = os.getenv("OPENAI_API_KEY", "")
    openai_base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    openai_default_model = os.getenv("OPENAI_DEFAULT_MODEL", "gpt-3.5-turbo")

    return ChatConfig(
        allowed_users=allowed_users,
        openai_api_key=openai_api_key,
        openai_base_url=openai_base_url,
        openai_default_model=openai_default_model,
    )


# 全局配置实例
_config: Optional[ChatConfig] = None


def get_config() -> ChatConfig:
    """获取全局配置实例"""
    global _config
    if _config is None:
        _config = load_config()
    return _config


def reload_config() -> ChatConfig:
    """重新加载配置"""
    global _config
    _config = load_config()
    return _config