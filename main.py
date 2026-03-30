from utils import (
    print_banner,
    print_separator,
    print_summary,
    validate_text,
    validate_num_sentences,
    get_sentence_count
)
from summarizer import summarize
from preprocessing import split_sentences


def get_text_input():
    print("\n📝 Enter or paste your text below.")
    print("   (When done, type  END  on a new line and press Enter)\n")
    print_separator()

    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break

    return ' '.join(lines)


def get_summary_length(num_available):
    print(f"\n🔢 How many sentences do you want in the summary?")
    print(f"   (Available sentences in text: {num_available})")
    print(f"   Recommended: 1 to {max(1, num_available // 3)} sentences\n")

    while True:
        try:
            raw = input("   Enter number: ").strip()
            valid, result = validate_num_sentences(raw, num_available)
            if valid:
                return result
            else:
                print(f"   ⚠️  {result}")
        except KeyboardInterrupt:
            print("\n\n👋 Exiting. Goodbye!")
            exit(0)


def run():
    print_banner()
    print("  This tool uses TF-IDF (Term Frequency–Inverse Document Frequency)")
    print("  and NLP preprocessing to extract the most important sentences.\n")
    print_separator()

    while True:
        text = get_text_input()

        is_valid, error = validate_text(text)
        if not is_valid:
            print(f"\n  ⚠️  {error}\n")
            continue

        sentences = split_sentences(text)
        num_available = len(sentences)

        print(f"\n  ✔ Text received. Found {num_available} sentence(s) and {len(text.split())} words.")

        if num_available < 2:
            print("  ⚠️  Not enough sentences to summarize. Please enter a longer paragraph.\n")
            continue

        num_sentences = get_summary_length(num_available)

        print("\n  ⏳ Generating summary using TF-IDF scoring...")
        summary = summarize(text, num_sentences=num_sentences)

        print_summary(summary, num_sentences)

        again = input("  🔄 Would you like to summarize another text? (yes/no): ").strip().lower()
        if again not in ('yes', 'y'):
            print("\n  👋 Thank you for using Smart Text Summarizer. Goodbye!\n")
            break
        print()
        print_separator()


if __name__ == '__main__':
    try:
        run()
    except KeyboardInterrupt:
        print("\n\n  👋 Interrupted. Goodbye!\n")
