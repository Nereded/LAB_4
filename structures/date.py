from dataclasses import dataclass


@dataclass
class Date:
    """
    Представляет дату в формате день-месяц-год.

    Attributes:
        day (int): День месяца
        month (int): Месяц
        year (int): Год
    """
    day: int
    month: int
    year: int

    def __init__(self, date_str: str):
        """
        Инициализирует объект Date из строки.

        Args:
            date_str (str): Строка с датой в формате ДД.ММ.ГГГГ
        """
        parts = date_str.split('.')
        self.day = int(parts[0])
        self.month = int(parts[1])
        self.year = int(parts[2])

    def __str__(self):
        """
        Возвращает строковое представление даты.

        Returns:
            str: Дата в формате ДД.ММ.ГГГГ
        """
        return f"{self.day:02d}.{self.month:02d}.{self.year:04d}"
