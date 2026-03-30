import re


def validate_text(text):
    if not text or text.strip() == '':
        return False, "Input text cannot be empty. Please enter a valid paragraph."

    if len(text.strip().split()) < 10:
        return False, "Text is too short. Please enter at least 10 words for a meaningful summary."

    return True, None


def validate_num_sentences(value, max_sentences):
    try:
        n = int(value)
    except ValueError:
        return False, "Please enter a valid whole number."

    if n <= 0:
        return False, "Number of sentences must be at least 1."

    if n > max_sentences:
        return False, f"Only {max_sentences} sentences found. Please enter a number between 1 and {max_sentences}."

    return True, n


def print_banner():
    banner = """
╔══════════════════════════════════════════════════════════╗
║                    SMART TEXT SUMMARIZER                 ║
║                 ~By Ayush Yadav 25BAI10946               ║
╚══════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_separator(char='─', length=60):
    print(char * length)


def print_summary(summary, num_sentences):
    print()
    print_separator('═')
    print(f"  📋 SUMMARY  ({num_sentences} sentence{'s' if num_sentences > 1 else ''} selected)")
    print_separator('═')
    print()

    words = summary.split()
    line = ''
    for word in words:
        if len(line) + len(word) + 1 > 70:
            print('  ' + line)
            line = word
        else:
            line = (line + ' ' + word).strip()
    if line:
        print('  ' + line)

    print()
    print_separator('─')
    print(f"  ✅ Summary complete! Words: {len(summary.split())}")
    print_separator('─')
    print()


def get_sentence_count(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return max(1, len([s for s in sentences if s.strip()]))
