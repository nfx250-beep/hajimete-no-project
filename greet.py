def greet(name: str) -> str:
    return f"こんにちは、{name}さん！"


if __name__ == "__main__":
    name = input("お名前を入力してください: ")
    print(greet(name))
