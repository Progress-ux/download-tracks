import logging
from pathlib import Path


def setup_logger(
    name: str = "app",
    log_file: Path = Path("app.log"),
    debug: bool = False,
    is_cli: bool = False
) -> logging.Logger:
    """
    Устанавливает логгер приложения для записи в файл и консоли

    Args:
        name: Имя логгера
        log_file: Путь к файлу логгирования
        debug: Устанавливает уровень логгирования (DEBUG || INFO)
        is_cli: Устанавливает обработчик консоли

    Returns:
        logging.Logger: Установленный логгер
    """
    log_file.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    if debug:
        logger.setLevel(logging.DEBUG)
    else:
        logger.setLevel(logging.INFO)

    logger.propagate = False

    if logger.handlers:
        return logger

    # Обработчик для файла
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(filename)s:%(lineno)d - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

    # Обработчик для консоли
    if is_cli:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        logger.addHandler(console_handler)

    return logger
