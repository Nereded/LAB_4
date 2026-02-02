import time
from structures.data_line import DataLine
from algorithms.boyer_moore_horspool import search as bmh_search
from algorithms.aho_corasick import dearch as ac_search


def read_input_file(filename, n):
    """
    Генератор для чтения данных из файла построчно.

    Args:
        filename (str): Путь к входному файлу
        n (int): Максимальное количество строк для чтения

    Yields:
        str: Строка данных из файла
    """
    with open(filename, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            if i >= n:
                break
            yield line.strip()


def parse_line(line):
    """
    Преобразует строку в объект DataLine.

    Args:
        line (str): Строка из входного файла

    Returns:
        DataLine: Объект с распарсенными данными
    """
    parts = line.split('\t')
    return DataLine(parts[0], parts[1], int(parts[2]), parts[3])


def write_output(filename, results, search_time):
    """
    Записывает результаты поиска в файл.

    Args:
        filename (str): Имя выходного файла
        results (list): Список кортежей (номер строки, DataLine)
        search_time (float): Время выполнения поиска
    """
    with open(filename, 'w', encoding='utf-8') as f:
        for idx, data_line in results:
            f.write(f"{idx}\t{str(data_line)}\n")
        f.write(f"Время поиска: {search_time:.4f} секунд\n")


def main():
    """
    Основная функция программы для выполнения поиска по данным.
    """
    input_file = "input.txt"
    n = int(input("Введите количество строк для обработки n (от 10 до 1000000): "))

    print("\n--- Параметры для алгоритма Боера-Мура-Хорспула ---")
    pattern_bmh = input("Введите шаблон для поиска: ")
    count_bmh = int(input("Введите количество вхождений шаблона: "))

    print("\n--- Параметры для алгоритма Ахо-Корасик ---")
    patterns_ac_input = input("Введите шаблоны (через запятую): ")
    patterns_ac = [p.strip() for p in patterns_ac_input.split(',')]
    count_ac = int(input("Введите количество шаблонов: "))

    results_bmh = []
    results_ac = []

    start_bmh = time.time()
    for i, line in enumerate(read_input_file(input_file, n)):
        data_line = parse_line(line)
        if bmh_search(pattern_bmh, count_bmh, data_line):
            results_bmh.append((i + 1, data_line))
    time_bmh = time.time() - start_bmh

    start_ac = time.time()
    for i, line in enumerate(read_input_file(input_file, n)):
        data_line = parse_line(line)
        if ac_search(patterns_ac, count_ac, data_line):
            results_ac.append((i + 1, data_line))
    time_ac = time.time() - start_ac

    write_output("output_boyer_moore_horspool.txt", results_bmh, time_bmh)
    write_output("output_aho_corasick.txt", results_ac, time_ac)

    print(f"\nРезультаты поиска:")
    print(f"Алгоритм Боера-Мура-Хорспула нашел {len(results_bmh)} строк за {time_bmh:.4f} секунд")
    print(f"Алгоритм Ахо-Корасик нашел {len(results_ac)} строк за {time_ac:.4f} секунд")


if __name__ == "__main__":
    main()