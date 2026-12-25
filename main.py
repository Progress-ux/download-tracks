import logging
from pathlib import Path

from download import download_via_cli
from init_log import setup_logger
from load_file import load_file_urls
from parser import ParserConfig, parse_args

logger = logging.getLogger("app")

def main():
    pars_config: ParserConfig = parse_args()

    setup_logger(debug=pars_config.debug, is_cli=True)

    logger.info("Logger initialized!")

    urls: list[str] = []

    if pars_config.file is not None:
        logger.info(f"File path: {pars_config.file}")
        try:
            urls = load_file_urls(pars_config.file)
        except FileNotFoundError:
            logger.error(f"File not found: {pars_config.file}")

    if pars_config.url is None and urls == []:
        logger.error("No URL or file provided!")
        return

    if pars_config.url:
        urls.append(pars_config.url)

    output_dir = Path(pars_config.output) if pars_config.output is not None else Path("./Downloads")

    output_dir.mkdir(parents=True, exist_ok=True)

    if not output_dir.is_dir():
        logger.error(f"Output directory not found: {output_dir}")
        return

    logger.info(f"Output directory: {output_dir}")

    for url in urls:
        logger.info(f"Downloading {url}")
        if not url:
            continue
        rc = download_via_cli(url, output_dir)
        if rc != 0:
            logger.error(f"Download failed for {url}, error code: {rc}")

if __name__ == "__main__":
    main()
