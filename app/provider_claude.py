"""Claude (Anthropic API) provider for the WaveMaker Generation Agent.

Single agentic loop — Claude handles multi-step workflows natively,
so we send the full prompt and let it drive tool calls until done.
"""

import json

import anthropic

from shared import (
    encode_image,
    handle_tool,
    tools_anthropic,
)


def _make_user_message(text: str, image_paths: list[str]) -> dict:
    """Build an Anthropic-format user message with optional base64 images."""
    content: list[dict] = []
    for img in image_paths:
        data, mt = encode_image(img)
        content.append({
            "type": "image",
            "source": {"type": "base64", "media_type": mt, "data": data},
        })
    content.append({"type": "text", "text": text})
    return {"role": "user", "content": content}


def run(
    system: str,
    skills: dict,
    text: str,
    image_paths: list[str],
    cfg: dict,
) -> dict:
    """Run a full agentic turn with Claude.

    Returns token-usage stats dict.
    """
    client = anthropic.Anthropic()
    messages: list[dict] = [_make_user_message(text, image_paths)]

    total_input = total_output = total_cache_write = total_cache_read = api_calls = 0

    while True:
        resp = client.messages.create(
            model=cfg["model"],
            max_tokens=cfg["max_tokens"],
            system=system,
            tools=tools_anthropic(),
            messages=messages,
        )

        api_calls += 1
        usage = resp.usage
        total_input += usage.input_tokens
        total_output += usage.output_tokens
        total_cache_write += getattr(usage, "cache_creation_input_tokens", 0) or 0
        total_cache_read += getattr(usage, "cache_read_input_tokens", 0) or 0

        tool_uses = []
        for block in resp.content:
            if block.type == "text":
                print(block.text)
            elif block.type == "tool_use":
                tool_uses.append(block)

        if resp.stop_reason == "end_turn" or not tool_uses:
            break

        messages.append({"role": "assistant", "content": resp.content})

        results = []
        for tu in tool_uses:
            tag = json.dumps(tu.input, ensure_ascii=False)[:80]
            print(f"  -> {tu.name}({tag})")
            result = handle_tool(tu.name, tu.input, skills)
            results.append({
                "type": "tool_result",
                "tool_use_id": tu.id,
                "content": result,
            })

        messages.append({"role": "user", "content": results})

    return {
        "api_calls": api_calls,
        "input": total_input,
        "output": total_output,
        "cache_write": total_cache_write,
        "cache_read": total_cache_read,
    }
