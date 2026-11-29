languages = {
    "Igbo": {
        "Hello": "Ndewo",
        "Water": "Mmiri",
        "Food": "Nri",
        "House": "Ulo",
        "Money": "Ego"
    },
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
    }
    "Tiv": {
    "Hello": "M sugh",
    "Water": "Mngu",
    "Food": "Ikyo",
    "Love": "Mhen",
    "Thank you": "M soo"
}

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
