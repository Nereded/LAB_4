def build_bad_char_table(pattern):
    """
    Строит таблицу плохих символов для алгоритма Боера-Мура-Хорспула.

    Args:
        pattern (str): Шаблон для поиска

    Returns:
        dict: Таблица смещений для символов
    """
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - i - 1
    return table


def count_in_text(pattern, text, max_count):
    """
    Подсчитывает вхождения шаблона в тексте.

    Args:
        pattern (str): Шаблон для поиска
        text (str): Текст для поиска
        max_count (int): Максимальное количество вхождений для поиска

    Returns:
        int: Количество найденных вхождений
    """
    pattern_len = len(pattern)
    if pattern_len == 0 or pattern_len > len(text):
        return 0

    bad_char = build_bad_char_table(pattern)
    i = 0
    occurrences = 0
    while i <= len(text) - pattern_len:
        j = pattern_len - 1
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        if j < 0:
            occurrences += 1
            i += pattern_len
        else:
            shift = bad_char.get(text[i + pattern_len - 1], pattern_len)
            i += shift
        if occurrences >= max_count:
            break
    return occurrences


def search(pattern, count, data_line):
    """
    Выполняет поиск шаблона в данных строки.

    Args:
        pattern (str): Шаблон для поиска
        count (int): Требуемое количество вхождений
        data_line (DataLine): Объект с данными строки

    Returns:
        bool: True если найдено достаточно вхождений, иначе False
    """
    search_text_fio = str(data_line.fio)
    occurrences_fio = count_in_text(pattern, search_text_fio, count)

    if occurrences_fio >= count:
        return True

    if occurrences_fio < count:
        search_text_desc = data_line.description
        occurrences_desc = count_in_text(pattern, search_text_desc, count - occurrences_fio)

        return (occurrences_fio + occurrences_desc) >= count

    return False
