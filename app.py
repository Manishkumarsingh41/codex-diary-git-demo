"""Codex Diary Git demo app."""


def greet(name):
    return f"Hello, {name}!"


def validate_login(username, password):
    """Return True when the login details look valid."""
    if not username or len(username) < 3:
        return False
    if not password or len(password) < 8:
        return False
    return True


if __name__ == "__main__":
    print(greet("Git learner"))
