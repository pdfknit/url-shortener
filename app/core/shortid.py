import secrets, string

ALPHABET = string.digits + string.ascii_letters  # 0-9a-zA-Z


def gen_code(n: int = 7) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(n))
