import asyncio

from characters import Hero, Slime, Goblin

async def main():
    hero = Hero("勇者", 15, 100, 2)
    slime = Slime("スライム", 8, 40, 3)
    goblin = Goblin("ゴブリン", 12, 60, 5)

asyncio.run(main())
