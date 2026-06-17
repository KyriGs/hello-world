from datetime import date


def greet(name):
    today = date.today()
    return f"Hello, {name}! Today is {today}."


if __name__ == "__main__":
    print(greet("World"))
