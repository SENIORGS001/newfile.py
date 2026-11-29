# BHU/26/04/09/0102 Ogunlowo Oluwateniola
# BHU/26/04/13/0006 Abang-ojie Soglad 
# BHU/26/10/04/0031 Audu Stephanie Zambrang
# BHU/26/04/13/0027 Yohanna Gideon 
# BHU/26/04/05/0110 Ezekwem Emmanuel makuochukwu

import json
import os

# Nigerian language dictionary
languages = {
    "Hausa": {
        "Hello": "Sannu",
        "Water": "Ruwa",
        "Food": "Abinci",
        "House": "Gida",
        "Money": "Kudi"
    },

    "Yoruba": {
        "Hello": "Bawo",
        "Water": "Omi",
        "Food": "Ounje",
        "House": "Ile",
        "Money": "Owo"
    },

    "Igbo": {
        "Hello": "Ndewo",
        "Water": "Mmiri",
        "Food": "Nri",
        "House": "Ulo",
        "Money": "Ego"
    },

    "Tiv": {
        "Hello": "M sugh",
        "Water": "Mngu"
    },

    "Efik": {
        "Hello": "M̀mọ́",
        "Water": "Mmɔñ"
    }
}

# Load previously saved translations
FILE = "translations.json"

if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    for language, words in saved_data.items():
        if language in languages:
            languages[language].update(words)


# Save translations
def save_dictionary():
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(
            languages,
            file,
            ensure_ascii=False,
            indent=4
        )


# Main translation function
def translate_word():

    print("\n===== NIGERIAN LANGUAGE TRANSLATOR =====")

    print("\nAvailable languages:")

    language_options = {
        "1": "Hausa",
        "2": "Yoruba",
        "3": "Igbo",
        "4": "Tiv",
        "5": "Efik"
    }

    for number, language in language_options.items():
        print(number + ". " + language)

    choice = input("\nChoose a language (1-5): ").strip()

    language = language_options.get(choice)

    if language is None:
        print("Invalid language selection!")
        return

    print("\nSelected language:", language)

    word = input("Enter an English word: ").strip().title()

    if not word:
        print("Please enter a word!")
        return

    # Check if the word exists
    if word in languages[language]:

        print("\nTranslation found!")
        print("English:", word)
        print(language + ":", languages[language][word])

    else:

        print("\nSorry! This word is not in our dictionary.")

        add = input(
            "Would you like to add this word? (yes/no): "
        ).strip().lower()

        if add == "yes":

            translation = input(
                "Enter the " + language + " translation: "
            ).strip()

            if translation:

                languages[language][word] = translation

                save_dictionary()

                print("\nWord added successfully!")
                print("English:", word)
                print(language + ":", translation)

            else:
                print("Translation cannot be empty.")

        else:
            print("Word was not added.")


# Main program loop
while True:

    translate_word()

    again = input(
        "\nWould you like to translate another word? (yes/no): "
    ).strip().lower()

    if again != "yes":

        print("\nThank you for using Nigerian Language Translator!")
        print("Goodbye!")

        break