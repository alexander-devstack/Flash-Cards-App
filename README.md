# Flashyyy – Tkinter Flashcard App

Flashyyy is a Python flashcard app built with Tkinter and pandas. It reads word pairs from a CSV file, shows them as flashcards, and lets you track which cards you have already learned across sessions.[file:373][file:378]

> Note: The default dataset uses French–English vocabulary, but any two-column CSV can be used to create custom decks.[file:378]

---

## Features

- Flashcards built from a CSV file using **pandas** for data loading and saving.[file:373][file:378]  
- Automatic card flip: front shows the prompt (e.g., French), then flips to the answer (e.g., English) after a short delay.[file:373]  
- “Right” button to mark a word as known and remove it from the learning pool.[file:373]  
- “Wrong” button to skip/keep a card in the pool and move to the next one.[file:373]  
- Progress persistence: remaining words are saved to `data/word_to_learn.csv` so you only see unlearned cards next time.[file:373]  
- Clean UI with card front/back images and icons for correct/incorrect answers.[file:373][file:374][file:375][file:376][file:377]

---

## How it works

### Data loading

- On startup, the app tries to read `data/word_to_learn.csv` using pandas.[file:373]  
- If that file does not exist, it falls back to `data/french_words.csv` as the original dataset.[file:373][file:378]  
- The resulting DataFrame is converted to a list of dictionaries (`to_learn`) where each item contains both columns (e.g., `French` and `English`).[file:373][file:378]

### Flashcard logic

- `next_card()`:
  - Cancels any pending flip timer.
  - Picks a random record from `to_learn`.
  - Updates the canvas to show the front side with the prompt language (default: French) and black text.
  - Schedules `flip_card()` to run after 3 seconds.[file:373]

- `flip_card()`:
  - Switches the card to the back image.
  - Updates the title to the answer language (default: English) with white text.[file:373]

- `is_known()`:
  - Removes the current card from `to_learn`.
  - Saves the remaining words to `data/word_to_learn.csv` via `pd.DataFrame(...).to_csv(index=False)`.
  - Immediately shows the next card.[file:373]

---

## UI overview

- Window:
  - Title: **"Flashyyy"**
  - Background color: `#B1DDC6`
  - Padding around the content.[file:373]

- Canvas:
  - Size: 800 × 526 with no highlight border.
  - Displays `card_front.png` / `card_back.png` centered as the card background.
  - Text elements:
    - Card title at the top (language label).
    - Large word text in the middle (prompt/answer).[file:373][file:374][file:375]

- Buttons:
  - Left button with `wrong.png` image calls `next_card()` (you did not know the word).
  - Right button with `right.png` image calls `is_known()` (you knew the word).[file:373][file:376][file:377]

---

## File structure

Suggested project layout:


.
├── main.py
├── data
│   ├── french_words.csv
│   └── word_to_learn.csv        # auto-created/updated
└── images
    ├── card_front.png
    ├── card_back.png
    ├── right.png
    └── wrong.png
french_words.csv: default deck with French and English columns.
word_to_learn.csv: auto-generated file containing only the words you still need to practice.

## Custom decks
You can replace the dataset with any two-column CSV:
1.Keep a header row with column names (e.g., Front,Back or Question,Answer).
2.Update the keys used in current_card[...] and the card titles in main.py to match your header names.[file:373][file:378]
Example csv:
Term,Definition
Python,A high-level programming language
List,A mutable sequence of items

## Requirements
1.Python 3.10+
2.Libraries:
tkinter (standard library)
pandas
random (standard library)[file:373]

How to run
1.Clone the repository and move into the project folder.
2.Ensure the data and images folders are present with the files listed above.[file:373][file:374][file:375][file:376][file:377]
3.Install dependencies (see Requirements).
4.Run the app:
bash
python main.py
5.Use the green Right button when you know a word, and the red Wrong button to move on without removing it from the deck.[file:373]

## Notes
This project is intended as a learning tool for practicing Tkinter, pandas, and basic state management.
It does not include advanced features like spaced repetition or multi-deck management (but the structure makes those extensions a good next step)
