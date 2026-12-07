"""
Generátor náhodných a dynamických testovacích dat a načítání externích datových sad.
Nahrazuje ad-hoc skládání řetězců a time.time() hacky.
"""

import json
import random
import string
import uuid
from pathlib import Path

# Cesta k adresáři s testovacími daty
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json_data(filename: str):
    """Načte a vrátí data ze zadaného JSON souboru v adresáři data/."""
    file_path = DATA_DIR / filename
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_random_email(prefix: str = "tester") -> str:
    """Vygeneruje unikátní e-mailovou adresu pomocí UUID4 (odolné vůči paralelním běhům)."""
    unique_suffix = uuid.uuid4().hex[:8]
    return f"{prefix}_{unique_suffix}@kitner-test.cz"


def generate_random_password(length: int = 12) -> str:
    """Vygeneruje silné náhodné heslo s garantovaným výskytem velkého písmene, malého písmene a číslice."""
    if length < 3:
        raise ValueError("Délka hesla musí být alespoň 3 znaky.")

    required_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
    ]
    all_characters = string.ascii_letters + string.digits
    remaining_chars = [random.choice(all_characters) for _ in range(length - len(required_chars))]
    password_chars = required_chars + remaining_chars
    random.shuffle(password_chars)
    return "".join(password_chars)


def generate_random_user(name_prefix: str = "Test Uživatel") -> dict:
    """Vygeneruje kompletní sadu údajů pro nového testovacího uživatele."""
    rand_id = random.randint(100, 999)
    return {
        "name": f"{name_prefix} {rand_id}",
        "email": generate_random_email(),
        "password": generate_random_password(10)
    }


def generate_valid_ico() -> str:
    """
    Vygeneruje platné 8místné IČO s kontrolním součtem podle oficiálního algoritmu modulo 11.
    """
    first_7 = [random.randint(0, 9) for _ in range(7)]
    if first_7[0] == 0:
        first_7[0] = random.randint(1, 9)
    
    weights = [8, 7, 6, 5, 4, 3, 2]
    weighted_sum = sum(d * w for d, w in zip(first_7, weights))
    rem = weighted_sum % 11
    if rem == 0:
        check_digit = 1
    elif rem == 1:
        check_digit = 0
    else:
        check_digit = 11 - rem
    
    return "".join(str(d) for d in first_7) + str(check_digit)


def generate_invalid_ico() -> str:
    """Vrátí neplatné IČO s chybným kontrolním součtem."""
    valid = generate_valid_ico()
    # Změníme poslední číslici, aby neseděl kontrolní součet
    last = int(valid[-1])
    wrong_last = (last + 1) % 10
    return valid[:-1] + str(wrong_last)

