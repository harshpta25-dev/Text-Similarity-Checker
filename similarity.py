"""Core logic: compare two texts and score how much was copied.
Uses only Python's standard library.

Command line:  python similarity.py first.txt second.txt
"""


import math
import string
import sys
from collections import Counter
from difflib import SequenceMatcher


PUNCTUATION = string.punctuation + "“”‘’—–…।"


def get_words(text):
    """'Hello, World!' -> ['hello', 'world']"""
    text = text.lower().replace("—", " ").replace("–", " ")
    words = (w.strip(PUNCTUATION) for w in text.split())
    return [w for w in words if w]


def phrase_overlap(a, b, size=3):
    """Share of the shorter text's 3-word phrases that also appear in the other."""
    size = min(size, len(a), len(b))
    phrases_a = {tuple(a[i:i + size]) for i in range(len(a) - size + 1)}
    phrases_b = {tuple(b[i:i + size]) for i in range(len(b) - size + 1)}
    return len(phrases_a & phrases_b) / min(len(phrases_a), len(phrases_b))


def order_similarity(a, b):
    """How much of the word sequence lines up, in order."""
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def vocabulary_similarity(a, b):
    """Cosine similarity of word counts: do both use the same words?"""
    count_a, count_b = Counter(a), Counter(b)
    dot = sum(count_a[w] * count_b[w] for w in count_a)
    length_a = math.sqrt(sum(n * n for n in count_a.values()))
    length_b = math.sqrt(sum(n * n for n in count_b.values()))
    return dot / (length_a * length_b)


def common_passages(a, b, min_words=3):
    """Runs of at least `min_words` words found in both texts."""
    blocks = SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()
    return [" ".join(a[m.a:m.a + m.size]) for m in blocks if m.size >= min_words]


def compare(text1, text2):
    a, b = get_words(text1), get_words(text2)
    if not a or not b:
        raise ValueError("Both texts need at least one word.")

    phrase = phrase_overlap(a, b)
    order = order_similarity(a, b)
    vocab = vocabulary_similarity(a, b)

    # Shared phrases are the strongest sign of copying, so they weigh most.
    score = 0.6 * phrase + 0.2 * order + 0.2 * vocab

    if score >= 0.6:
        verdict = "Likely copied"
    elif score >= 0.3:
        verdict = "Partly similar, check by hand"
    else:
        verdict = "Little sign of copying"

    return {
        "score": round(score * 100, 1),
        "phrase": round(phrase * 100, 1),
        "order": round(order * 100, 1),
        "vocabulary": round(vocab * 100, 1),
        "verdict": verdict,
        "passages": common_passages(a, b),
    }


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python similarity.py first.txt second.txt")
    with open(sys.argv[1], encoding="utf-8") as f1, open(sys.argv[2], encoding="utf-8") as f2:
        result = compare(f1.read(), f2.read())
    print(f"{result['verdict']} ({result['score']}%)")
    print(f"Phrases: {result['phrase']}%  Order: {result['order']}%  Vocabulary: {result['vocabulary']}%")
    for passage in result["passages"]:
        print(" -", passage)


if __name__ == "__main__":
    main()
