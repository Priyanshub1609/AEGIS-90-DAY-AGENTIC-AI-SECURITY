from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage

# Tools that AEGIS must never execute without a future
# explicit approval workflow.

BLOCKED_TOOLS = {
    "delete_file",
    "run_shell_command",
    "send_payment"
}

@wrap_tool_call
def safety_middleware(request, handler):

    """
    Inspect every tool call before execution.
    Block restricted actions and monitor permitted calls.
    """

    tool_name = request.tool_call['name']
    tool_id = request.tool_call['id']

    #Security check
    if tool_name in BLOCKED_TOOLS:
        print(f"[SECURITY] Blocked restricted tool: {tool_name}")

        return ToolMessage(
            content=f"Security policy blocked tool: {tool_name}",
            tool_call_id=tool_id,
            status = "error"
        )

    # Monitor permitted tool calls
    print(f"[MIDDLEWARE] Tool requested: {tool_name}")

    try:
        result = handler(request)
        print(f"[MIDDLEWARE] Tool completed: {tool_name}")
        return result

    except Exception as error:
        print(f"[MIDDLEWARE] Tool failed: {error}")
        raise