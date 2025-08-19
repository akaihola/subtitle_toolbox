import dataclasses
from pathlib import Path

import click
import typed_settings as ts
from platformdirs import user_config_path

from subtitle_toolbox.settings import Settings
from subtitle_toolbox.split_srt_lines import split_srt_lines


@click.group()
@ts.click_options(
    Settings,
    ts.default_loaders("subtitle_toolbox", [user_config_path("subtitle_toolbox.toml")]),
)
def cli(settings: Settings) -> None:
    """A command line tool for manipulating subtitle files."""
    # Show the effective configuration and exit if --show-config is used
    if settings.show_config:
        click.echo(f"Effective configuration: {dataclasses.asdict(settings)}")
        return


@cli.command()
@click.argument(
    "srt_path", type=click.Path(exists=True, dir_okay=False, path_type=Path)
)
def split(srt_path: Path) -> None:
    """Split single-line subtitles into two lines."""
    split_srt_lines(srt_path)


if __name__ == "__main__":
    cli()
