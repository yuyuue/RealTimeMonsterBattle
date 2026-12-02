"""概要

アプリのエントリーポイント

"""

import asyncio
import time

# from controller import Controller
from characters import Enemy, Hero, Slime, Goblin
# from views import Viewer

async def attack_enemy_loop_with_interval(
        enemy: Enemy,
        hero: Hero,
        start_time: float) -> None:
    """概要
    
    エネミーが勇者に攻撃するループを作る
    
    """
    while not hero.is_dead():
        if enemy.is_dead():
            # このアプリでは勇者 or 敵の全滅でキャンセルされるのでエネミーが死ぬと永遠に待つ
            await asyncio.sleep(1000000000)
        enemy.attack(hero)
        print((
            f"[{time.perf_counter() - start_time:.2f}]{enemy.name}の攻撃！ "
            f"{hero.name}に{enemy.power}のダメージ！"
            f"({hero.name}の残り体力:{hero.health})"))
        await asyncio.sleep(enemy.attack_interval)

async def attack_hero_loop_with_interval(
        hero: Hero,
        enemies: list[Enemy],
        start_time: float) -> None:
    """概要
    
    勇者がエネミーに順番に攻撃するループを作る
    
    """
    for enemy in enemies:
        while True:
            hero.attack(enemy)
            print((
                f"[{time.perf_counter() - start_time:.2f}]{hero.name}の攻撃！ "
                f"{enemy.name}に{hero.power}のダメージ！"
                f"({enemy.name}の残り体力:{enemy.health})"))
            if enemy.is_dead():
                print(f"[{time.perf_counter() - start_time:.2f}]{enemy.name}は倒れた！")
                break
            await asyncio.sleep(hero.attack_interval)

async def main():
    """概要

    アプリのエントリーポイント

    """
    # viewer = Viewer()
    # controller = Controller(hero, [slime, goblin], viewer)
    # await controller.battle()

    start_time = time.perf_counter()

    print("start")

    hero = Hero("勇者", 15, 100, 2)
    slime = Slime("スライム", 8, 40, 3)
    goblin = Goblin("ゴブリン", 12, 60, 5)

    # 勇者がエネミーに順番に攻撃するタスクを作成
    hero_attack_task = asyncio.create_task(
        attack_hero_loop_with_interval(hero, [slime, goblin], start_time))

    # エネミーが勇者に攻撃するタスクを作成
    slime_attack_task = asyncio.create_task(
        attack_enemy_loop_with_interval(slime, hero, start_time))
    goblin_attack_task = asyncio.create_task(
        attack_enemy_loop_with_interval(goblin, hero, start_time))

    # どれかタスク終わった時点で全部キャンセル
    _, pending = await asyncio.wait(
        [hero_attack_task, slime_attack_task, goblin_attack_task],
        return_when=asyncio.FIRST_COMPLETED
    )

    for task in pending:
        task.cancel()

    if hero.is_dead():
        # 勇者が死んでたら敗北
        print(f"[{time.perf_counter() - start_time:.2f}]敗北！")
    else:
        # 勇者が生きてたら勝利
        print(f"[{time.perf_counter() - start_time:.2f}]勝利！")

asyncio.run(main())
