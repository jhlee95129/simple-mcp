from fastmcp import FastMCP

# MCP 서버 인스턴스 생성
mcp = FastMCP("MyFastMCPServer")

# AI가 사용할 도구(Tool) 정의
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """두 숫자를 더하는 도구입니다."""
    return a + b

if __name__ == "__main__":
    # stdio를 통해 클라이언트와 통신
    mcp.run()
