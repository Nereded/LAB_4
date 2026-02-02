from dataclasses import dataclass, field
from typing import Dict, Set


@dataclass
class AhoNode:
    """
    Узел автомата Ахо-Корасик.

    Attributes:
        id (int): Уникальный идентификатор узла
        goto (Dict[str, AhoNode]): Переходы по символам
        fail (AhoNode): Ссылка на узел неудачи
        out (Set[str]): Множество выходных шаблонов
    """
    id: int
    goto: Dict[str, 'AhoNode'] = field(default_factory=dict)
    fail: 'AhoNode' = None
    out: Set[str] = field(default_factory=set)

    def __init__(self, node_id: int):
        """
        Инициализирует узел автомата Ахо-Корасик.

        Args:
            node_id (int): Уникальный идентификатор узла
        """
        self.id = node_id
        self.goto = {}
        self.fail = None
        self.out = set()
