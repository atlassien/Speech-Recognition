from command_utils import classify_command


def test_classifies_common_commands() -> None:
    assert classify_command("Open Google") == "open_google"
    assert classify_command("what is your name") == "identity"
    assert classify_command("please shut down") == "exit"


def test_none_and_unknown_commands_are_safe() -> None:
    assert classify_command(None) == "empty"
    assert classify_command("play a song") == "unknown"
