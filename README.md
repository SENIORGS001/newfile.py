languages = {
    "Igbo": {
        "Hello": "Ndewo",
        "Water": "Mmiri",
        "Food": "Nri",
        "House": "Ulo",
        "Money": "Ego"
    },

print("===== NIGERIAN LANGUAGE TRANSLATOR =====")

print("Available languages:")
print("1. Hausa")
print("2. Yoruba")
print("3. Igbo")
print("4. Tiv")
print("5. Efik")

language_options = {
    "1": "Hausa",
    "2": "Yoruba",
    "3": "Igbo",
    "4": "Tiv",
    "5": "Efik"
}

choice = input("\nChoose a language: ").strip()

language = language_options.get(choice)

if language is None:
    print("Invalid language selection!")
    retur
