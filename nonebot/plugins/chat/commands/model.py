"""/model 指令 - 切换模型"""

from nonebot.adapters.onebot.v11 import MessageEvent

from . import register_command, CommandHandler
from ..session import SessionManager
from ..llm import get_llm


@register_command("model")
async def handle_model(event: MessageEvent, session_mgr: SessionManager, content: str) -> str:
    """
    处理 /model 指令

    用法: /model gpt-4
    用法: /model (查看当前模型)
    """
    content = content.strip()

    llm = get_llm()

    if not content:
        # 显示当前模型
        current_model = llm.get_current_model()
        return f"当前模型: {current_model}\n使用 /model <模型名> 切换模型"

    # 切换模型
    try:
        await llm.set_model(content)
        return f"已切换到模型: {content}"
    except Exception as e:
        return f"切换模型失败: {str(e)}"