"""概要

アプリで使用するキャラクターのモデルを定義する

"""


class Character:
    """概要

    キャラクターのスーパークラス

    Attributes:
        name (str): 名前
        power (int): 攻撃力
        health (int): 体力
        attack_interval (int): 攻撃間隔
    """

    MIN_HEALTH = 0

    def __init__(self, name: str, power: int, health: int, attack_interval: int):
        self._name = name
        self._power = power
        self._health = health
        self._attack_interval = attack_interval

    @property
    def name(self) -> str:
        """概要

        名前のgetter

        Returns:
            str: 名前
        """
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    @property
    def power(self) -> int:
        """概要

        攻撃力のgetter

        Returns:
            int: 攻撃力
        """
        return self._power

    @power.setter
    def power(self, value: int):
        self._power = value

    @property
    def health(self) -> int:
        """概要

        体力のgetter

        Returns:
            int: 体力
        """
        return self._health

    @health.setter
    def health(self, value: int):
        if value < self.MIN_HEALTH:
            raise ValueError("体力が最低値を下回っています。")

    @property
    def attack_interval(self) -> int:
        """概要

        攻撃間隔のgetter

        Returns:
            int: 攻撃間隔
        """
        return self._attack_interval

    @attack_interval.setter
    def attack_interval(self, value: int):
        self._attack_interval = value

    def is_dead(self) -> bool:
        """死亡確認

        死んでいるかを確認する

        Returns:
            bool: 死んでいればTrue, そうでなければFalseを返す
        """
        return self._health <= 0

    def damaged(self, damage: int) -> None:
        """ダメージ

        引数で指定したダメージを受ける

        Args:
            damage (int): 受けるダメージ
        """
        self._health = max(self._health - damage, self.MIN_HEALTH)

    async def _attack(self, target: Character) -> None:
        """アタック

        引数で指定したターゲットに攻撃力分のダメージを与える

        Args:
            target (:obj:`Character`): 攻撃対象のキャラクター
        """
        target.damaged(self._power)


class Hero(Character):
    """概要

    勇者のクラス

    """


class Enemy(Character):
    """概要

    敵のスーパークラス

    """


class Slime(Enemy):
    """概要

    スライムのクラス

    """


class Goblin(Enemy):
    """概要

    ゴブリンのクラス

    """
