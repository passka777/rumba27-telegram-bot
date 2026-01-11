from pathlib import Path

# Путь к файлу с запрещёнными словами
BAD_WORDS_FILE = Path(__file__).parent / "ru_profane_words.txt"


def load_bad_words() -> set[str]:
    """
    Загружает список запрещённых слов из txt-файла.
    Одна строка — одно слово.
    """
    bad_words = set()

    try:
        with open(BAD_WORDS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip().lower()
                if word:
                    bad_words.add(word)
    except FileNotFoundError:
        print("[ERROR] Файл ru_profane_words.txt не найден")
    except Exception as e:
        print(f"[ERROR] Ошибка при чтении blacklist: {e}")

    print(f"[INFO] Загружено запрещённых слов: {len(bad_words)}")
    return bad_words


# Загружаем blacklist ОДИН РАЗ при старте
BAD_WORDS = load_bad_words()
