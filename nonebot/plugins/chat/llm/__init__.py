"""LLM 模块 - 大语言模型接口"""

from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from ..config import get_config


class BaseLLM(ABC):
    """LLM 抽象基类"""

    @abstractmethod
    async def chat(
        self,
        message: str,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None,
    ) -> str:
        """
        发送消息并获取回复

        Args:
            message: 用户消息
            model: 使用的模型，None 则使用默认
            system_prompt: 系统提示词
            history: 对话历史

        Returns:
            模型回复文本
        """
        pass

    @abstractmethod
    async def set_model(self, model: str) -> bool:
        """
        设置当前使用的模型

        Args:
            model: 模型名称

        Returns:
            是否设置成功
        """
        pass

    @abstractmethod
    def get_current_model(self) -> str:
        """获取当前使用的模型名称"""
        pass


def get_llm() -> BaseLLM:
    """获取 LLM 实例（工厂函数）"""
    config = get_config()
    # 目前只支持 OpenAI，后续可扩展其他模型
    from .openai import OpenAILLM
    return OpenAILLM(
        api_key=config.openai_api_key,
        base_url=config.openai_base_url,
        default_model=config.openai_default_model,
    )