"""概要

表示の処理を担当

"""

class Viewer():
    """概要

    表示の処理を行うクラス

    """

    def __init__(self) -> None:
        pass

    def print_console(self, message:str) -> None:
        """概要

        コンソールに出力する

        Args:
            message (str): 出力するメッセージ
        """
        print(message)
