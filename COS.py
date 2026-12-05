 # File for saving translations
FILE = "translations.json"


# Load saved translations
if os.path.exists(FILE):
    try:
        with open(FILE, "r", encoding="utf-8") as file:
            saved_data = json.load(file)

        for language, words in saved_data.items():
            if language in languages and isinstance(words, dict):
                languages[language].update(words)

    except (json.JSONDecodeError, OSError):
        pass
