#!/usr/bin/env python3
"""Filter Claude Code session .jsonl files into readable transcripts for insight mining.

Keeps: user messages (highest signal) and the head of assistant text blocks.
Drops: tool calls, tool results, thinking, and everything else (noise).

Usage:
  filter_transcript.py <file.jsonl>... [--since 2026-09-04] [--assistant-chars 300]

Output lines:  [YYYY-MM-DDTHH:MM] USER: ...   /   [YYYY-MM-DDTHH:MM] ASSISTANT: ...
Interrupt markers ("[Request interrupted by user]") arrive as user messages and
are preserved automatically.
"""
import argparse
import json


def texts_from_content(content):
    if isinstance(content, str):
        return [content]
    out = []
    if isinstance(content, list):
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                out.append(block.get("text", ""))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--since", default="", help="skip records before this ISO date/time prefix")
    ap.add_argument("--assistant-chars", type=int, default=300)
    args = ap.parse_args()

    for path in args.files:
        print(f"===== {path} =====")
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                ts = (rec.get("timestamp") or "")[:16]
                if args.since and ts and ts < args.since:
                    continue
                rtype = rec.get("type")
                msg = rec.get("message") or {}
                content = msg.get("content")
                if rtype == "user":
                    if isinstance(content, list) and all(
                        isinstance(b, dict) and b.get("type") == "tool_result" for b in content
                    ):
                        continue
                    for txt in texts_from_content(content):
                        txt = txt.strip()
                        if txt:
                            print(f"[{ts}] USER: {txt}")
                elif rtype == "assistant":
                    for txt in texts_from_content(content):
                        txt = txt.strip()
                        if txt:
                            print(f"[{ts}] ASSISTANT: {txt[: args.assistant_chars]}")


if __name__ == "__main__":
    main()
