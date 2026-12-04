"""Pure command classification helpers for the voice assistant."""

from __future__ import annotations


def classify_command(command: str | None) -> str:
    text = (command or "").strip().lower()
    if not text:
        return "empty"
    if "exit" in text or "shutdown" in text or "shut down" in text:
        return "exit"
    if "open google" in text:
        return "open_google"
    if "open youtube" in text:
        return "open_youtube"
    if "open pythongeeks" in text:
        return "open_pythongeeks"
    if "open gmail" in text:
        return "open_gmail"
    if "what is your name" in text or "who are you" in text:
        return "identity"
    if "what can you do" in text:
        return "capabilities"
    if any(greeting in text.split() for greeting in ("hello", "hi", "hey")):
        return "greeting"
    return "unknown"
