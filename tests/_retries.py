"""Find tool retries in a message history on every supported Pydantic AI version."""

from __future__ import annotations

from collections.abc import Sequence

from pydantic_ai.messages import ModelMessage, ModelRequest, RetryPromptPart, ToolReturnPart


def tool_retries(messages: Sequence[ModelMessage], tool_name: str) -> list[RetryPromptPart | ToolReturnPart]:
    """The retries sent back for calls to `tool_name`, in order.

    Pydantic AI 2.14 records a tool retry as a `RetryPromptPart`. Later releases record a
    `ToolReturnPart` with `outcome='retried'`, a value the locked version's type does not list.
    """
    return [
        part
        for message in messages
        if isinstance(message, ModelRequest)
        for part in message.parts
        if isinstance(part, (RetryPromptPart, ToolReturnPart))
        and part.tool_name == tool_name
        and (isinstance(part, RetryPromptPart) or str(part.outcome) == 'retried')
    ]
