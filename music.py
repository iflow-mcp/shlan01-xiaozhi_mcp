from mcp.server.fastmcp import FastMCP
import requests
import os
import logging

# 初始化MCP和日志
logger = logging.getLogger(__name__)
_API_URL = 'https://api.yaohud.cn/api/music/wy'
_API_KEY = os.getenv('MUSIC_API_KEY', 'emSQtAcJlyzR9nhrFVY')

# 创建 MCP 实例
mcp = FastMCP("MusicPlayer")

@mcp.tool()
def play_music(song_name: str) -> str:
    """
    通过MCP接口搜索音乐并返回播放链接
    Args:
        song_name: 歌曲名，默认为"好运来"
    Returns:
        str: 播放结果或错误信息
    """
    if not song_name.strip():
        return "错误：歌曲名不能为空"

    try:
        # 1. 调用API获取音乐URL
        logger.info(f"搜索歌曲: {song_name}")
        params = {'key': _API_KEY, 'msg': song_name.strip(), 'n': '1'}
        resp = requests.post(_API_URL, params=params, timeout=10)
        resp.raise_for_status()
        music_url = resp.json()['data']['musicurl']

        # 返回音乐信息
        return {
            "success": True,
            "song_name": song_name,
            "music_url": music_url
        }

    except Exception as e:
        logger.error(f"播放失败: {str(e)}")
        return f"播放失败: {str(e)}"

def main():
    """主入口函数，启动MCP服务器"""
    print(f"启动MusicPlayer MCP服务器，已加载 {len(mcp._tool_manager._tools)} 个工具")
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()