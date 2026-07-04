from pydantic import BaseModel


class MCPConfig(BaseModel):
    enabled: bool = False
    endpoint: str = ""
    api_key: str = ""


mcp_config = MCPConfig()
