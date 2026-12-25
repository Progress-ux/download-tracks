import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ParserConfig:
    debug: bool = False
    url: str | None = None
    file: str | None = None
    output: Path | None = None

def parse_args(argv: list[str] | None = None) -> ParserConfig:
    """
    Parse command line arguments and return a ParserConfig object.

    Params:
    argv: List of command line arguments. If None, use sys.argv.

    Returns:
    ParserConfig object containing the parsed arguments.
    """
    parser = argparse.ArgumentParser(description="DownloadTracks")

    parser.add_argument("-d", "--debug", action="store_true", help="Enable debug mode")

    parser.add_argument("-u", "--url", help="Track URL")
    parser.add_argument("-f", "--file", help="File with URLS")
    parser.add_argument("-o", "--output", help="Output dir")

    args = parser.parse_args(argv)
    return ParserConfig(debug=args.debug, url=args.url, file=args.file, output=args.output)
