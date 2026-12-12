"""最小示例：确认本地 Python 环境和仓库都能正常跑。"""


def greet(name: str) -> str:
    return f"你好，{name}！仓库已经能跑了。"


if __name__ == "__main__":
    print(greet("世界"))
