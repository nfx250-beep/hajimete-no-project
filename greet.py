def greet(name: str, lang: str = "ja") -> str:
    if lang == "en":
        return f"Hello, {name}!"
    return f"こんにちは、{name}さん！"


if __name__ == "__main__":
    name = input("お名前を入力してください: ")
    print(greet(name))
