# simple-mcp

[FastMCP](https://github.com/jlowin/fastmcp) 기반의 간단한 MCP(Model Context Protocol) 서버 예제입니다. 두 숫자를 더하는 `add_numbers` 도구를 제공합니다.

## 요구 사항

- Python >= 3.14
- [uv](https://github.com/astral-sh/uv)

## 설치

```bash
git clone git@github.com:jhlee95129/simple-mcp.git
cd simple-mcp
uv sync
```

## 실행

```bash
uv run python server.py
```

서버는 stdio를 통해 MCP 클라이언트와 통신합니다.

## 제공 도구

| 도구 | 설명 | 파라미터 | 반환 |
|------|------|----------|------|
| `add_numbers` | 두 숫자를 더합니다 | `a: int`, `b: int` | `int` |

## MCP 클라이언트 설정

Claude Code 등 MCP 클라이언트의 설정에 다음을 추가합니다. `--directory` 경로는 본인 환경에 맞게 수정하세요.

```json
{
  "mcpServers": {
    "my-mcp-server": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "/path/to/simple-mcp",
        "python",
        "server.py"
      ]
    }
  }
}
```

## 라이선스

MIT
