# -*- coding: utf-8 -*-
"""
XiaoZhi MCP - 多功能AI工具集成平台
主入口文件，统一提供所有MCP工具
"""
import os
import sys
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

# 加载环境变量
load_dotenv()

# 创建主MCP服务器实例
mcp = FastMCP("xiaozhi_mcp")

# 导入所有工具模块
try:
    from Amap_MCP import mcp as amap_mcp
    # 将Amap_MCP的工具注册到主服务器
    for name, tool in amap_mcp._tool_manager._tools.items():
        mcp._tool_manager._tools[name] = tool
except Exception as e:
    print(f"警告：无法加载Amap_MCP模块: {e}")

try:
    from music import mcp as music_mcp
    # 将music的工具注册到主服务器
    for name, tool in music_mcp._tool_manager._tools.items():
        mcp._tool_manager._tools[name] = tool
except Exception as e:
    print(f"警告：无法加载music模块: {e}")

try:
    from stock_query import mcp as stock_mcp
    # 将stock_query的工具注册到主服务器
    for name, tool in stock_mcp._tool_manager._tools.items():
        mcp._tool_manager._tools[name] = tool
except Exception as e:
    print(f"警告：无法加载stock_query模块: {e}")

try:
    from web_news import mcp as news_mcp
    # 将web_news的工具注册到主服务器
    for name, tool in news_mcp._tool_manager._tools.items():
        mcp._tool_manager._tools[name] = tool
except Exception as e:
    print(f"警告：无法加载web_news模块: {e}")

try:
    from ragflow_mcp import mcp as ragflow_mcp
    # 将ragflow_mcp的工具注册到主服务器
    for name, tool in ragflow_mcp._tool_manager._tools.items():
        mcp._tool_manager._tools[name] = tool
except Exception as e:
    print(f"警告：无法加载ragflow_mcp模块: {e}")

def main():
    """主入口函数，启动MCP服务器"""
    print(f"启动XiaoZhi MCP服务器，已加载 {len(mcp._tool_manager._tools)} 个工具")
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()