from dataclasses import dataclass
from .date import Date
from .fio import FIO


@dataclass
class DataLine:
    """
    Представляет строку данных из входного файла.

    Attributes:
        date (Date): Дата из строки
        fio (FIO): ФИО из строки
        number (int): Число из строки
        description (str): Описание из строки
    """
    date: Date
    fio: FIO
    number: int
    description: str

    def __init__(self, date_str: str, fio_str: str, number: int, description: str):
        """
        Инициализирует объект DataLine из строковых данных.

        Args:
            date_str (str): Строка с датой в формате ДД.ММ.ГГГГ
            fio_str (str): Строка с ФИО
            number (int): Числовое значение
            description (str): Текстовое описание
        """
        self.date = Date(date_str)
        self.fio = FIO(fio_str)
        self.number = number
        self.description = description

    def __str__(self):
        """
        Возвращает строковое представление объекта.

        Returns:
            str: Строковое представление в формате файла
        """
        return f"{str(self.date)}\t{str(self.fio)}\t{self.number}\t{self.description}"
