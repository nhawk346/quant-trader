"""Console entry point: `quant-trader` starts the MCP server over stdio."""


def main() -> None:
    from mcp_server.server import mcp

    mcp.run()


if __name__ == "__main__":
    main()
