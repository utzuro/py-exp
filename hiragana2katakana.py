
def katakana_to_hiragana(text: str) -> str:
    """
    Convert Katakana characters in the input text to Hiragana.
    """
    return "".join(
        chr(ord(char) - 0x60) if "ァ" <= char <= "ヶ" 
        else "ば" if char == "ヷ" 
        else "び" if char == "ヸ"
        else "べ" if char == "ヹ"
        else "ぼ" if char == "ヺ"
        else char 
        for char in text
    )


KANA_VOWEL_MAP = {
    'あ': 'あ', 'か': 'あ', 'さ': 'あ', 'た': 'あ', 'な': 'あ', 'は': 'あ', 'ま': 'あ', 'や': 'あ', 'ら': 'あ', 'わ': 'あ',
    'い': 'い', 'き': 'い', 'し': 'い', 'ち': 'い', 'に': 'い', 'ひ': 'い', 'み': 'い', 'り': 'い',
    'う': 'う', 'く': 'う', 'す': 'う', 'つ': 'う', 'ぬ': 'う', 'ふ': 'う', 'む': 'う', 'ゆ': 'う', 'る': 'う',
    'え': 'え', 'け': 'え', 'せ': 'え', 'て': 'え', 'ね': 'え', 'へ': 'え', 'め': 'え', 'れ': 'え',
    'お': 'お', 'こ': 'お', 'そ': 'お', 'と': 'お', 'の': 'お', 'ほ': 'お', 'も': 'お', 'よ': 'お', 'ろ': 'お', 'を': 'お',
    'ん': 'ん', 'ゃ': 'あ', 'ゅ': 'う', 'ょ': 'お',
}

def expand_long_vowels(text: str) -> str:
    result = []
    for i, ch in enumerate(text):
        if ch == 'ー' and i > 0:
            prev = text[i - 1]
            vowel = KANA_VOWEL_MAP.get(prev, 'ー')
            result.append(vowel)
        else:
            result.append(ch)
    return ''.join(result)



while True:
    user_input = input("Enter katakana symbols: ")
    o =katakana_to_hiragana(user_input)
    o = expand_long_vowels(o)
    print(f"{o}")
