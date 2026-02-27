"""指令模块"""

from typing import Dict, Callable, Awaitable, Tuple
from nonebot.adapters.onebot.v11 import MessageEvent

from ..session import SessionManager

# 指令处理函数类型
CommandHandler = Callable[[MessageEvent, SessionManager, str], Awaitable[str]]

# 指令注册表
_commands: Dict[str, CommandHandler] = {}


def register_command(name: str):
    """指令注册装饰器"""
    def decorator(func: CommandHandler) -> CommandHandler:
        _commands[name] = func
        return func
    return decorator


def get_command(name: str) -> CommandHandler | None:
    """获取指令处理函数"""
    return _commands.get(name)


def list_commands() -> Tuple[str, ...]:
    """列出所有已注册的指令"""
    return tuple(_commands.keys())