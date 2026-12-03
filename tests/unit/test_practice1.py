import pytest

from practice1.practice1 import hello_world, repeat_three_times


def test_hello_world():
    assert hello_world("test") == "Hello world!: test"


def test_repeat_three_times_basic():
    assert repeat_three_times("apple") == "apple\napple\napple"


@pytest.mark.parametrize(
    "value, expected",
    [
        ("hi", "hi\nhi\nhi"),
        ("123", "123\n123\n123"),
        ("A B", "A B\nA B\nA B"),
        ("ok!", "ok!\nok!\nok!"),
    ],
)
def test_repeat_three_times_parametrize(value, expected):
    assert repeat_three_times(value) == expected


def test_empty_value_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        repeat_three_times("   ")


def test_whitespace_is_stripped_before_repeating():
    # TDD 測試：在主程式還沒加上 .strip() 之前跑這支會亮紅燈，加上後變綠燈
    assert repeat_three_times("  hello  ") == "hello\nhello\nhello"
