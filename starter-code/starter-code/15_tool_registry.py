import json

# Clean tool-dispatch pattern when your agent grows beyond 1 tool
TOOL_REGISTRY = {
    "get_order_status": lambda order_id: f"Order {order_id}: Shipped",
    "cancel_order": lambda order_id: f"Order {order_id}: Cancellation requested",
}

def execute_tool(name: str, raw_args: str) -> str:
    func = TOOL_REGISTRY.get(name)
    if not func:
        return f"Error: Unknown tool '{name}'"
    return func(**json.loads(raw_args))

# Example test run:
print(execute_tool("get_order_status", '{"order_id": "1042"}'))