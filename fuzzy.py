from rapidfuzz import fuzz

examples = [
    ("進撃の巨人", "進撃の巨人"),                   # exact match
    ("進撃の巨人", "進撃の巨人 第1部"),           # prefix
    ("進撃の巨人", "第1部 進撃の巨人"),           # same tokens, different order
    ("進撃の巨人", "巨人の進撃"),                 # reversed tokens
    ("進撃の巨人", "進 擊 の 巨 人"),             # with spaces
    ("進撃の巨人", "しんげきのきょじん"),         # hiragana version
    ("進撃の巨人", "シンゲキノキョジン"),         # katakana
    ("進撃の巨人", "新劇の巨人"),                 # typo (進 vs 新)
    ("進撃の巨人", "進撃ノ巨人"),                 # katakana "ノ"
    ("進撃の巨人", "ワンピース"),                 # completely different
]

def display_scores(query, candidate):
    print(f"\nQuery: {query}")
    print(f"Candidate: {candidate}")
    print(f"  ratio:             {fuzz.ratio(query, candidate):.2f}")
    print(f"  partial_ratio:     {fuzz.partial_ratio(query, candidate):.2f}")
    print(f"  token_sort_ratio:  {fuzz.token_sort_ratio(query, candidate):.2f}")
    print(f"  token_set_ratio:   {fuzz.token_set_ratio(query, candidate):.2f}")

query = "進撃の巨人"

for candidate in examples:
    display_scores(query, candidate[1])

