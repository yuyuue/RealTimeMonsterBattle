"""概要

システムのコントローラーのモデルを定義する

"""

from characters import Enemy, Hero


class Controller:
    """概要

    ゲームのコントローラー

    Attributes:
        hero (Hero):勇者
        enemies (list[Enemy]):敵キャラのリスト
        is_battle_over (bool):戦闘が終了しているかどうか
    """

    def __init__(self, hero: Hero, enemies: list[Enemy] | None = None) -> None:
        self._hero = hero
        if enemies is None:
            self._enemies = []
        else:
            self._enemies = enemies
        self._is_battle_over = False

    @property
    def hero(self) -> Hero:
        """概要

        勇者のgetter

        Returns:
            Hero:勇者
        """
        return self._hero

    @hero.setter
    def hero(self, value: Hero) -> None:
        self._hero = value

    @property
    def enemies(self) -> list[Enemy]:
        """概要

        敵キャラのリストのgetter

        Returns:
            list[Enemy]:敵キャラのリスト
        """
        return self._enemies

    @enemies.setter
    def enemies(self, value: list[Enemy]) -> None:
        self._enemies = value

    def add_enemy(self, enemy: Enemy) -> None:
        """概要

        敵キャラを追加する

        Args:
            enemy (Enemy | None):追加する敵キャラ
        """
        self._enemies.append(enemy)

    def remove_enemy(
        self, enemy: Enemy | None = None, index: int | None = None
    ) -> None:
        """概要

        敵キャラを削除する

        Args:
            enemy (Enemy | None):削除する敵キャラ
            index (int | None):削除する敵キャラのインデックス
        """
        if enemy is not None:
            self._enemies.remove(enemy)
        elif index is not None:
            del self._enemies[index]

    def get_enemy(self, index: int) -> Enemy:
        """概要

        敵キャラを取得する

        Args:
            index (int):取得する敵キャラのインデックス

        Returns:
            Enemy:取得した敵キャラ
        """
        return self._enemies[index]
