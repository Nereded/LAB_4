from structures.aho_node import AhoNode


def build_automaton(patterns):
    """
    Строит автомат Ахо-Корасик для набора шаблонов.

    Args:
        patterns (list): Список строк-шаблонов для поиска

    Returns:
        AhoNode: Корневой узел построенного автомата
    """
    root = AhoNode(0)
    node_id_counter = 1

    for pattern in patterns:
        node = root
        for char in pattern:
            if char not in node.goto:
                node.goto[char] = AhoNode(node_id_counter)
                node_id_counter += 1
            node = node.goto[char]
        node.out.add(pattern)

    queue = []
    for ch, node in root.goto.items():
        node.fail = root
        queue.append(node)

    while queue:
        rnode = queue.pop(0)
        for ch, unode in rnode.goto.items():
            queue.append(unode)
            fnode = rnode.fail
            while fnode and ch not in fnode.goto:
                fnode = fnode.fail
            unode.fail = fnode.goto[ch] if fnode else root
            unode.out |= unode.fail.out
    return root


def search_in_text(patterns, text):
    """
    Ищет шаблоны в тексте с помощью автомата Ахо-Корасик.

    Args:
        patterns (list): Список строк-шаблонов для поиска
        text (str): Текст для поиска

    Returns:
        set: Множество найденных шаблонов
    """
    automaton = build_automaton(patterns)
    found_patterns = set()
    node = automaton

    for char in text:
        while node and char not in node.goto:
            node = node.fail
        if not node:
            node = automaton
            continue
        node = node.goto[char]
        found_patterns.update(node.out)

    return found_patterns


def dearch(patterns, count, data_line):
    """
    Выполняет поиск шаблонов в данных строки.

    Args:
        patterns (list): Список строк-шаблонов для поиска
        count (int): Требуемое количество найденных шаблонов
        data_line (DataLine): Объект с данными строки

    Returns:
        bool: True если найдено достаточно шаблонов, иначе False
    """
    search_text_fio = str(data_line.fio)
    found_fio = search_in_text(patterns, search_text_fio)

    if len(found_fio) >= count:
        return True

    remaining_patterns = [p for p in patterns if p not in found_fio]

    if len(remaining_patterns) < (count - len(found_fio)):
        return False

    search_text_desc = data_line.description
    found_desc = search_in_text(remaining_patterns, search_text_desc)

    total_found = len(found_fio.union(found_desc))

    return total_found >= count
