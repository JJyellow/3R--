from click.testing import CliRunner

from practice1.scripts.practice1_script import practice1_cli


def test_command_prints_repeated_value():
    # 請將 ["--value", "banana"] 替換成你在 practice1_script.py 設定的實際參數寫法
    result = CliRunner().invoke(practice1_cli, ["--repeat", "banana"])
    assert result.exit_code == 0
    assert "banana\nbanana\nbanana" in result.output
    # assert "banana\nbanana\napple" in result.output
