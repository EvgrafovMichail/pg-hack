class StoryTellerBaseError(Exception):
    """Обощенная ошибка формирования отчета."""


class DataLoaderError(StoryTellerBaseError):
    """Ошибка загрузки данных."""
