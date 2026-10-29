"""概要

アプリのエントリーポイント

"""

import asyncio

from characters import Hero, Slime, Goblin
from views import Viewer


async def main():
    """概要

    アプリのエントリーポイント

    """
    viewer = Viewer()
    hero = Hero("勇者", 15, 100, 2)
    slime = Slime("スライム", 8, 40, 3)
    goblin = Goblin("ゴブリン", 12, 60, 5)

    viewer.print_console("========== BATTLE START ==========")


asyncio.run(main())
