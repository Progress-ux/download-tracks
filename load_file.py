from pathlib import Path


def load_file_urls(filepath):
    """
    Load URLs from a file.

    Args:
    filepath (str): The path to the file containing URLs.

    Returns:
    list: A list of URLs.

    Raises:
    FileNotFoundError: If the file does not exist.
    """
    if not Path(filepath).exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    urls = []
    with open(filepath, 'r', encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)

    return urls
