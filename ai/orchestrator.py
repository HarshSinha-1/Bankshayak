import json
import logging

from django.conf import settings
from django.core.serializers.json import DjangoJSONEncoder

from .services import generate_response
from .prompts import SYSTEM_PROMPT
from .exceptions import AIServiceError, ToolExecutionError
from .tools.registry import get_tool_definitions
from .tools.executor import execute_tool


logger = logging.getLogger(__name__)


def run_chat(user_message, customer):
    """
    Manage the complete AI tool-calling lifecycle.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": user_message,
        },
    ]

    tools = get_tool_definitions()
                
    total_tool_calls = 0
    tool_results = []

    for round_number in range(
        settings.AI_MAX_TOOL_ROUNDS + 1
    ):

        # 1. Send messages and available tools to AI.
        response = generate_response(
            messages=messages,
            tools=tools,
        )

        if not response.choices:
            raise AIServiceError("Invalid AI response.")

        assistant_message = response.choices[0].message

        tool_calls = assistant_message.tool_calls or []

        # 2. If no tools are requested, return final reply.
        if not tool_calls:

            reply = assistant_message.content

            if not reply or not reply.strip():
                raise AIServiceError("Empty AI response.")

            return {
                "reply": reply,
                "tool_results": tool_results,
            }

        # 3. Enforce execution limits.
        if round_number >= settings.AI_MAX_TOOL_ROUNDS:
            raise AIServiceError("Tool round limit exceeded.")

        if (
            total_tool_calls + len(tool_calls)
            > settings.AI_MAX_TOOL_CALLS
        ):
            raise AIServiceError("Tool call limit exceeded.")

        # 4. Preserve the assistant's tool request.
        messages.append({
            "role": "assistant",
            "content": assistant_message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments,
                    },
                }
                for call in tool_calls
            ],
        })

        # 5. Execute each requested tool.
        for tool_call in tool_calls:

            total_tool_calls += 1

            tool_name = tool_call.function.name
            raw_arguments = tool_call.function.arguments

            try:
                result = execute_tool(
                    tool_name=tool_name,
                    raw_arguments=raw_arguments,
                    customer=customer,
                )

                tool_results.append({
                    "tool": tool_name,
                    "data": result,
                })

            except ToolExecutionError:

                logger.warning(
                    "AI tool execution rejected."
                )

                result = {
                    "error": "Tool request rejected."
                }

            # 6. Return the tool result to the AI.
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(
                    result,
                    cls=DjangoJSONEncoder,
                ),
            })

    raise AIServiceError(
        "Unable to complete AI request."
    )