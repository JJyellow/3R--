import pytest
from click.testing import CliRunner

from practice1.practice1 import hello_world
from practice1.scripts.practice1_script import practice1_cli


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


def test_repeat_option_repeats_input_value():
    result = CliRunner().invoke(practice1_cli, ["--repeat", "123"])

    assert result.exit_code == 0
    assert result.output == "123\n123\n123\n"


def test_message_option_still_prompts_when_omitted():
    result = CliRunner().invoke(practice1_cli, input="hello\n")

    assert result.exit_code == 0
    assert "Hello world!: hello" in result.output
