"""Integration tests for the practice1 CLI."""

from click.testing import CliRunner

from practice1.scripts.practice1_script import practice1_cli


def test_cli_valid_csv() -> None:
    """Verify CLI prints expected dimensions and RGB means."""
    runner = CliRunner()
    result = runner.invoke(
        practice1_cli, ["data/heart_16x16.csv", "--width", "16", "--height", "16"]
    )
    assert result.exit_code == 0
    assert "Dimensions: 16x16" in result.output
    assert "R mean: 239.41" in result.output
    assert "G mean: 154.80" in result.output
    assert "B mean: 168.16" in result.output


def test_cli_bad_csv_fails() -> None:
    """Verify CLI exits with non-zero status on invalid CSV."""
    runner = CliRunner()
    result = runner.invoke(
        practice1_cli, ["data/bad_pixels.csv", "--width", "5", "--height", "2"]
    )
    assert result.exit_code != 0
    assert "Missing required column" in result.output
