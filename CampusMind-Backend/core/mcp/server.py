class MCPServer:
    def __init__(self) -> None:
        self.enabled = False

    def handle(self, payload: dict) -> dict:
        return {"status": "mock", "payload": payload}
