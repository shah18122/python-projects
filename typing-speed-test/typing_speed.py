"""
Times how fast you can retype a random sentence and reports two numbers:
your speed in words per minute and how closely your text matched the target.
"""
import random
import time

SENTENCES = [
    "The quick brown fox jumps over the lazy dog",
    "Practice makes perfect when learning to type fast",
    "Python is a powerful and beginner friendly language",
    "Typing speed improves with daily consistent practice",
    "Clean code is easier to read debug and maintain",
]


def accuracy(expected, typed):
    matches = sum(1 for a, b in zip(expected, typed) if a == b)
    return matches / max(len(expected), len(typed)) * 100 if expected or typed else 0


def run_test():
    sentence = random.choice(SENTENCES)
    print("\nType this sentence as fast and accurately as you can:\n")
    print(f"  👉 {sentence}\n")
    input("Press Enter when ready...")

    start = time.time()
    typed = input("\n> ")
    elapsed = time.time() - start

    words = len(typed.split())
    wpm = words / (elapsed / 60) if elapsed > 0 else 0
    acc = accuracy(sentence, typed)

    print(f"\n⏱️  Time: {elapsed:.1f}s")
    print(f"🚀 Speed: {wpm:.1f} WPM")
    print(f"🎯 Accuracy: {acc:.1f}%")


if __name__ == "__main__":
    print("=== Typing Speed Test ===")
    run_test()
    while input("\nTry again? (y/n): ").strip().lower() == "y":
        run_test()
