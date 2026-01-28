"""
MCP WebSocket Server

This server implements an MCP (Model Context Protocol) server with sample tools for testing.
"""

import asyncio
import websockets
import json
import logging
from typing import Any
from mcp.server.fastmcp import FastMCP

# Configure logging to stderr (safe for stdio transport)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("mcp-websocket")

# MCP Tools
@mcp.tool()
async def get_data() -> str:
    """Get sample data from the server.

    Returns:
        str: Sample data string
    """
    data = "Here is your data!"
    logger.info("get_data tool called")
    return data

@mcp.tool()
async def send_message(message: str) -> str:
    """Echo a message back to the caller.

    Args:
        message: The message to echo

    Returns:
        str: The echoed message
    """
    logger.info(f"send_message tool called with: {message}")
    return f"Echo: {message}"

@mcp.tool()
async def get_server_info() -> str:
    """Get information about the server.

    Returns:
        str: Server information
    """
    logger.info("get_server_info tool called")
    return "MCP WebSocket Server v0.1.0 running on stdio transport"

def main():
    """Main entry point to run the MCP server."""
    logger.info("Starting MCP WebSocket Server")
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()