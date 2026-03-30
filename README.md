# Smart Text Summarizer

A CLI tool that reads a block of text and picks out the sentences that matter most. Built with Python, NLTK, and scikit-learn as part of an AI/ML course project.

---

## What it does

You paste in an article or paragraph, tell it how many sentences you want back, and it returns a trimmed-down version — using the original sentences, not a rephrased version.

The approach is called **extractive summarization**. Rather than trying to understand and rewrite the text, it scores each sentence using TF-IDF and pulls out the ones with the highest information density. Simple, but it works surprisingly well on most factual text.

---

## How TF-IDF scoring works here

TF-IDF stands for Term Frequency–Inverse Document Frequency. The short version:

- **TF** — how often a word appears in a sentence
- **IDF** — how rare that word is across all sentences in the text

A sentence scores high when it contains words that show up a lot *within that sentence* but not everywhere else. Those tend to be the sentences carrying the unique, specific ideas — the ones worth keeping.

---

## Project layout

```
text-summarizer/
├── main.py           # entry point, handles the CLI flow
├── summarizer.py     # TF-IDF scoring and sentence selection
├── preprocessing.py  # tokenization, cleaning, stopword removal
├── utils.py          # input validation, output formatting
├── requirements.txt
└── README.md
```

---

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/your-username/text-summarizer.git
cd text-summarizer
```

**2. Create a virtual environment** (optional but worth it)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

Installs `scikit-learn`, `nltk`, and `numpy`.

---

## Running it

```bash
python main.py
```

The tool walks you through it:

1. Paste your text and type `END` on a new line when done
2. It tells you how many sentences it found
3. You pick how many to include in the summary
4. It prints the result

---

## Example

**Input:**

```
Artificial intelligence is transforming the world at an unprecedented pace.
Machine learning, a subset of AI, enables computers to learn from data without
being explicitly programmed. Deep learning, which uses neural networks with
many layers, has achieved remarkable results in image recognition and natural
language processing. Companies like Google, Amazon, and Microsoft are investing
billions of dollars in AI research. The healthcare industry is using AI to
diagnose diseases earlier and more accurately than ever before. Self-driving
cars powered by AI could revolutionize transportation. However, experts warn
that AI also poses risks, including job displacement and ethical concerns.
Governments around the world are beginning to create regulations for AI use.
The future of AI depends on how well humans and machines can work together.
END
```

**Output (3 sentences):**

```
╔══════════════════════════════════════════════════════════╗
║            SMART TEXT SUMMARIZER (TF-IDF + NLP)          ║
║                ~By Ayush Yadav 25BAI10946                ║
╚══════════════════════════════════════════════════════════╝

  ✔ Text received. Found 9 sentence(s) and 121 words.

  Enter number: 3

  ⏳ Generating summary...

════════════════════════════════════════════════════════════
  📋 SUMMARY  (3 sentences selected)
════════════════════════════════════════════════════════════

  Machine learning, a subset of AI, enables computers to learn
  from data without being explicitly programmed. Companies like
  Google, Amazon, and Microsoft are investing billions of dollars
  in AI research. The healthcare industry is using AI to diagnose
  diseases earlier and more accurately than ever before.

  ✅ Summary complete! Words: 52
```

---

## Under the hood

```
Input text
    ↓
Split into sentences       (NLTK sent_tokenize)
    ↓
Clean each sentence        (lowercase, strip special chars)
    ↓
Tokenize into words        (NLTK word_tokenize)
    ↓
Remove stopwords           (NLTK stopwords corpus)
    ↓
TF-IDF vectorization       (sklearn TfidfVectorizer)
    ↓
Score each sentence        (sum of TF-IDF values per row)
    ↓
Pick top N sentences       (sorted by score, restored to original order)
    ↓
Display summary
```

---

## Dependencies

| Package | Used for |
|---|---|
| `nltk` | Sentence splitting, word tokenization, stopwords |
| `scikit-learn` | TF-IDF vectorization |
| `numpy` | Numerical sentence scoring |

---

## Notes

This was built as a course submission to demonstrate basic NLP concepts — tokenization, stopword filtering, and TF-IDF — using only standard Python libraries. It's not trying to compete with transformer-based summarizers; the goal was to keep it readable and straightforward.

Works best on informational text (news articles, essays, documentation). Results on conversational or poetic text will vary.
