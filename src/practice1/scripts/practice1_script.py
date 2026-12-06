"""CLI script for the practice1 package. This will be called on the command line."""

import click

from practice1.practice1 import analyze_pixel_csv


@click.command()
@click.argument("csv_path", type=click.Path(exists=True))
@click.option(
    "--width", required=True, type=int, help="Expected image width in pixels."
)
@click.option(
    "--height", required=True, type=int, help="Expected image height in pixels."
)
@click.version_option()
def practice1_cli(csv_path: str, width: int, height: int) -> None:
    """Validate an RGB pixel CSV and print dimensions and channel means."""
    try:
        result = analyze_pixel_csv(csv_path, width=width, height=height)
    except ValueError as exc:
        raise click.ClickException(str(exc)) from exc

    means = result["channel_means"]
    click.echo(f"Dimensions: {result['width']}x{result['height']}")
    click.echo(f"R mean: {means['r']:.2f}")
    click.echo(f"G mean: {means['g']:.2f}")
    click.echo(f"B mean: {means['b']:.2f}")
