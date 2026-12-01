"""CLI script for the practice1 package. This will be called on the command line"""

import click

from practice1.practice1 import hello_world, repeat_three_times



@click.command()
@click.option("--message", help="Type a message to say")
@click.option(
    "--repeat",
    help="Repeat the input value three times",
)
@click.version_option()
def practice1_cli(message, repeat):
    """Example script. This function is referenced in setup.cfg"""
    if repeat is not None:
        click.echo(repeat_three_times(repeat))
    else:
        if message is None:
            message = click.prompt("message")
        click.echo(hello_world(message))
