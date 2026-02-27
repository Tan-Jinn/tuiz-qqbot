"""/chat 指令 - 与大模型对话"""

from nonebot import logger
from nonebot.adapters.onebot.v11 import MessageEvent

from . import register_command, CommandHandler
from ..session import SessionManager
from ..llm import get_llm


@register_command("chat")
async def handle_chat(event: MessageEvent, session_mgr: SessionManager, content: str) -> str:
    """
    处理 /chat 指令

    用法: /chat 你好
    """
    if not content.strip():
        return "请输入要发送的内容，例如: /chat 你好"

    llm = get_llm()

    # 获取用户会话
    session = session_mgr.get_session(event.get_user_id())

    try:
        # 调用 LLM
        reply = await llm.chat(
            message=content,
            system_prompt=session.role_prompt,
            history=session.history,
        )

        # 更新对话历史
        session.add_message("user", content)
        session.add_message("assistant", reply)

        return reply
    except Exception as e:
        logger.error(f"Chat command error: {e}")
        return f"对话失败: {str(e)}"