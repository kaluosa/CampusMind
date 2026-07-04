class MCPClient:
    def __init__(self) -> None:
        self.enabled = False

    def send(self, data: dict) -> dict:
        return {"status": "mock", "data": data}
