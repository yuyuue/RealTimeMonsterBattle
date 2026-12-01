"""概要

システムのコントローラーのモデルを定義する

"""

import asyncio
import time

from characters import Enemy, Hero
from views import Viewer

class Controller:
    """概要

    ゲームのコントローラー

    Attributes:
        hero (Hero):勇者
        enemies (list[Enemy]):敵キャラのリスト
        is_battle_over (bool):戦闘が終了しているかどうか
        viewer (Viewer):ビュー
        start_time_counter (float | None):戦闘開始時間
    """

    def __init__(
        self, hero: Hero,
        enemies: list[Enemy] | None = None,
        viewer: Viewer = Viewer()
    ) -> None:
        """概要

        コントローラのイニシャライザ
        """
        self._hero = hero
        if enemies is None:
            self._enemies = []
        else:
            self._enemies = enemies
        self._viewer = viewer
        self._start_time_counter = None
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

    @property
    def is_battle_over(self) -> bool:
        """概要

        戦闘が終了しているかどうかのgetter

        Returns:
            bool:戦闘が終了していればTrue, そうでなければFalseを返す
        """
        return self._is_battle_over


    async def battle(self) -> None:
        """概要

        戦闘を行う
        """
        self._start_battle()
        # 全てのエネミーが勇者に攻撃
        attack_tasks: list[asyncio.Task[Enemy | Hero | None]] = []
        for enemy in self._enemies:
            attack_tasks.append(
                asyncio.create_task(self.attack_with_interval(enemy, self.hero))
                )
        # 勇者が1匹目のエネミーに攻撃
        attack_tasks.append(
            asyncio.create_task(self.attack_with_interval(self.hero, self.enemies[0]))
            )

        # 結果取得
        for task in asyncio.as_completed(attack_tasks):
            dead_character = await task
            if isinstance(dead_character, Hero):
                # 残りのタスクを全てキャンセル
                for i in attack_tasks:
                    i.cancel()
                break
            elif isinstance(dead_character, Enemy):
                # エネミーが残っているか確認
                for enemy in self._enemies:
                    # エネミー残ってる -> 勇者が別のエネミー攻撃するタスク予約
                    if not enemy.is_dead():
                        attack_tasks.append(
                            asyncio.create_task(self.attack_with_interval(self.hero, enemy))
                        )
                        break
                else:
                    # エネミー全滅 -> タスクキャンセル
                    for i in attack_tasks:
                        i.cancel()
                    break
            elif dead_character is None:
                pass

        self._end_battle()

    def _start_battle(self) -> None:
        """概要

        戦闘を開始する
        """
        self._viewer.print_console("========== BATTLE START ==========")
        self._start_time_counter = time.perf_counter()

    def _end_battle(self) -> None:
        """概要

        戦闘を終了する
        """
        if self._hero.is_dead():
            self._viewer.print_console("========== 敗北 ==========")
        else:
            self._viewer.print_console("========== 勝利 ==========")
        self._viewer.print_console("========== BATTLE END ==========")


    async def attack_with_interval(
            self,
            attacker: Hero | Enemy,
            target: Hero | Enemy
        ) -> Hero | Enemy | None:
        """概要

        攻撃間隔で攻撃を行う

        キャラクターが死んだときに死んだキャラクターを返す

        Args:
            attacker (Hero | Enemy):攻撃するキャラクター
            target (Hero | Enemy):攻撃されるキャラクター
        
        Returns:
            (Hero | Enemy | None):死んだキャラクター
        """
        if attacker.is_dead():
            return attacker
        elif target.is_dead():
            return target
        while not self._is_battle_over:
            if attacker.is_dead() or target.is_dead():
                break
            attacker.attack(target)
            self._viewer.print_console(f"{attacker.name}の攻撃！{target.name}に{attacker.power}のダメージ！")
            if attacker.is_dead() or target.is_dead():
                break
            await asyncio.sleep(attacker.attack_interval)
        if attacker.is_dead():
            return attacker
        elif target.is_dead():
            return target
        else:
            return None
