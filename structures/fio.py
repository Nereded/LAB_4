from dataclasses import dataclass


@dataclass
class FIO:
    """
    Представляет ФИО человека.

    Attributes:
        surname (str): Фамилия
        name (str): Имя
        patronymic (str): Отчество
    """
    surname: str
    name: str
    patronymic: str

    def __init__(self, fio_str: str):
        """
        Инициализирует объект FIO из строки.

        Args:
            fio_str (str): Строка с ФИО через пробелы
        """
        parts = fio_str.split()
        self.surname = parts[0]
        self.name = parts[1]
        self.patronymic = parts[2]

    def __str__(self):
        """
        Возвращает строковое представление ФИО.

        Returns:
            str: ФИО в формате "Фамилия Имя Отчество"
        """
        return f"{self.surname} {self.name} {self.patronymic}"
