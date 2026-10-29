"""概要

システムのコントローラーのモデルを定義する

"""

from characters import Enemy, Hero


class Controller:
    """概要

    ゲームのコントローラー

    Attributes:
        hero (:obj:`Hero`):勇者
        enemies (list(:obj:`Enemy`)):敵キャラのリスト
    """

    def __init__(self, hero: Hero, enemies: list[Enemy]) -> None:
        self._hero = hero
        self._enemies = enemies

    @property
    def hero(self) -> Hero:
        """概要

        勇者のgetter

        Returns:
            :obj:`Hero`:勇者
        """
        return self._hero

    @hero.setter
    def hero(self, value: Hero) -> None:
        self._hero = value
