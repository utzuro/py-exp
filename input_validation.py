import unicodedata
while True:
    # get input from the user
    user_input = input("Enter a symbol: ")

    result = unicodedata.normalize('NFKC', user_input).strip().lower()
    print(f"Normalized input: \"{result}\"")


