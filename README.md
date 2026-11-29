# BHU/26/04/09/0102 Ogunlowo Oluwateniola
# BHU/26/04/13/0006 Abang-ojie Soglad 
# BHU/26/10/04/0031 Audu Stephanie Zambrang
# BHU/26/04/13/0027 Yohanna Gideon 
# BHU/26/04/05/0110 Ezekwem Emmanuel makuochukwu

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
    },
    "Tiv": {
    "Hello": "M sugh",
    "Water": "Mngu",
    "Food": "Ikyo",
    "Love": "Mhen",
    "Thank you": "M soo"
},
"Efik": {
    "Hello": "M̀mọ́",
    "Water": "Mmɔñ",
    "Thank you": "Sosongo",
    "Love": "Ima",
    "Friend": "Ufan"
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
