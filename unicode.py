import unicodedata

ja_string = "ジョジョの 奇　妙な冒険‼️。"

if __name__ == "__main__":
    # Normalize the string to NFC form
    normalized_string = unicodedata.normalize('NFKC', ja_string).lower()
    
    # Print the original and normalized strings
    print(f"Original String: {ja_string}")
    print(f"Normalized String: {normalized_string}")
