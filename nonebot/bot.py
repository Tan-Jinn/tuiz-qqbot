import os
import nonebot
from nonebot.adapters.onebot.v11 import Adapter as OneBotV11Adapter
from nonebot import logger

nonebot.init()

driver = nonebot.get_driver()
driver.register_adapter(OneBotV11Adapter)

# 加载本地插件目录（与 bot.py 同级的 plugins/）
plugin_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plugins")
logger.info(f"Loading plugins from {plugin_dir}")
nonebot.load_plugins(plugin_dir)

nonebot.run()

