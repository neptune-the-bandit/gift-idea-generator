
# Gift Idea Generator

A Python command-line application that recommends gift ideas based on a recipient's interests, age, and the buyer's budget. Instead of asking users to name the recipient's interests directly, it uses a seven-question survey to infer interests from their activities, habits, and preferences.

> **Project status:** Early development / terminal-based prototype. Recommendations come from a local JSON catalog, not live shopping results.

## Overview

Buying a thoughtful gift is difficult when you don't know exactly what someone wants. Gift Idea Generator asks about the recipient, translates selected survey answers into interest tags, and searches a catalog for suitable suggestions.

The project is also a hands-on Python learning exercise covering functions, modules, loops, nested data structures, JSON, validation, and frequency counting.

## Current features

- **Seven-question recipient survey:** Questions cover leisure activities, ideal weekends, activities they might try, favorite discussion topics, existing belongings, preferred gifts, and willingness to try something new.
- **Multiple selections:** Users can select more than one answer to each question.
- **Answer validation:** Survey responses are checked against the answer IDs for the current question.
- **Interest inference:** Selected answer IDs are translated into interest tags using a separate JSON mapping.
- **Frequency-based interest ranking:** Python's `collections.Counter` identifies the five most frequent inferred interests.
- **Gift matching:** Gifts are checked against the strongest interest tags, recipient age, and the entered budget.
- **Editable local catalog:** Gifts, survey questions, and answer-to-interest mappings are stored separately as JSON files.

## Requirements

- Python 3 (a reasonably recent Python 3 release)
- A terminal or command prompt
- No third-party Python packages are currently required; the project uses the Python standard library.

## Installation and running

1. Clone the repository:

   ```bash
   git clone https://github.com/neptune-the-bandit/gift-idea-generator.git
   ```

2. Change into its directory:

   ```bash
   cd gift-idea-generator
   ```

3. Run the application:

   ```bash
   python3 giftmapping.py
   ```

   On systems where `python` already refers to Python 3, `python giftmapping.py` may also work.

**Important:** Run the command from the repository root. The current `data_loader.py` opens JSON files using paths relative to the process's working directory; running the script from another directory may result in `FileNotFoundError`.

## How to use it

1. Read each question and its labeled answer choices (for example, `1a`, `1b`).
2. Enter one answer ID, or multiple IDs separated by a **comma and a space**. For example:

   ```text
   1a, 1b
   ```

3. Complete all seven questions.
4. Enter a positive budget. The program accepts decimal values, such as `45.50`.
5. Enter the recipient's age as a positive whole number.
6. Read the resulting gift suggestions printed in the terminal.

The questionnaire is currently fixed-order: selecting an answer does **not** change which question appears next.

### Example of the input format

```text
1st Question
How does this person usually spend their free time?

1a) Playing video games or board games
1b) Reading books or enjoying stories
...

Please make your choice: 1a, 1b
```

This is an illustration of the survey interface, not a guarantee of any particular recommendation output.

## How recommendations work

The recommendation process has four stages:

1. **Collect answers:** `questionnaire.py` displays questions from `questions.json` and collects selected answer IDs.
2. **Translate answers into interests:** `giftmapping.py` looks up those IDs in `interestmapping.json`, which associates answers with one or more interest tags.
3. **Rank interests:** The program counts occurrences of inferred tags using `Counter` and takes the five most frequent interests.
4. **Filter gifts:** A gift qualifies when it matches at least two of those selected top interests, its age range contains the recipient's age (inclusive), and its estimated price is within the budget.

For example, a survey answer about video or board games might map to the tags `gaming` and `games`. A gaming-related gift can match those tags even if it also has additional tags such as `technology`. **Matching does not require the interest lists to be identical.**

The recommendation system is **rule-based**. It does not use a machine-learning model, a generative AI API, retailer inventories, or live pricing.

## Project structure

```text
gift-idea-generator/
├── giftmapping.py         # Program entry point, scoring, budget/age input, gift matching
├── questionnaire.py       # Survey display and answer collection
├── data_loader.py         # Loads the three JSON files
├── gifts.json             # Gift catalog and attributes
├── questions.json         # Survey text and answer identifiers
├── interestmapping.json   # Answer ID -> interest tag mapping
└── README.md              # Project documentation
```

### Python modules

| File | Responsibility |
| --- | --- |
| `giftmapping.py` | Starts the current command-line workflow, converts responses into interest scores, and selects eligible gifts. |
| `questionnaire.py` | Displays each survey question and validates the selected answer identifiers. |
| `data_loader.py` | Reads local JSON data and exposes it to the other modules. |

### JSON files

#### `gifts.json`

A list of gift objects. Each gift includes:

```json
{
  "name": "Gaming Mouse",
  "interests": ["games", "gaming", "technology"],
  "min_age": 12,
  "max_age": 99,
  "price": 40
}
```

- `name`: Display name of the gift.
- `interests`: List of searchable interest tags.
- `min_age` / `max_age`: Suggested age range, inclusive.
- `price`: Estimated price in euros, used for budget filtering.

These are illustrative prices, **not** verified purchase prices. Suggested ages are not substitutes for manufacturers' safety recommendations.

#### `questions.json`

A list of question objects. Each question includes a sequence label, question text, and a dictionary of answer IDs and their display text:

```json
{
  "sequence": "1st Question",
  "question": "How does this person usually spend their free time?",
  "answers": {
    "1a": "Playing video games or board games",
    "1b": "Reading books or enjoying stories"
  }
}
```

Answer IDs matter: they connect the survey to the separate interest mapping. Maintain unique, stable IDs when editing questions.

#### `interestmapping.json`

Maps answer IDs to lists of interest tags used by `gifts.json`. The repository currently stores the mappings in a JSON list containing dictionary entries, for example:

```json
[
  {
    "1a": ["games", "gaming", "technology"],
    "1b": ["books", "reading", "stories"]
  }
]
```

This is a simplified illustration of the file's structure, not the complete mapping. Any new interest tag should be used consistently between mapping data and gift records. Some answers may have no specific interest mapping.

## Customizing the data

### Add a gift

Add a new object to the list in `gifts.json`, using the same fields and appropriate value types. Use an existing interest tag where relevant; add new tags only when the questionnaire mapping can meaningfully identify them.

### Change a survey question

Edit its text or answer text in `questions.json`. Keep an answer's existing ID when changing only its wording, so existing mappings remain associated with the intended answer.

### Change interest associations

Edit the corresponding answer ID in `interestmapping.json`. Tags are strings and need to match the tags attached to gifts exactly.

All three data files must remain valid JSON. Unlike Python code, JSON does not allow comments or trailing commas.

## Current limitations

This is a learning project and its first interactive version, not a production recommendation service.

- **Fixed questionnaire:** All seven questions are asked in order; no adaptive follow-up questions yet.
- **Coarse interests:** The tag system identifies broad interests, not detailed preferences such as a specific board-game genre.
- **Limited catalog:** Recommendations are selected from a finite local list; the program cannot search shops or invent new catalog items.
- **Estimated prices:** Budget filtering is based on manually entered estimates, which may not match store prices.
- **Two-tag threshold:** A gift must match at least two of the five highest-frequency interests. This can exclude potentially relevant gifts or result in no suggestions.
- **Input formatting:** Multiple choices are parsed using a comma followed by a space. Other separators or spacing may not be accepted as intended.
- **Duplicate answers:** The current survey validation may accept the same answer ID more than once, which can affect interest frequencies.
- **No saved user profiles:** Answers and results are not persisted between runs.
- **No graphical interface or hosted service:** The current application is used through the terminal.
- **No automated tests currently included in the repository.**

If no gifts satisfy the filters, the current terminal output may contain an empty recommendation list.

## Troubleshooting

### `FileNotFoundError` for a JSON file

Run the program from the directory containing the `.py` and `.json` files:

```bash
cd gift-idea-generator
python3 giftmapping.py
```

### Survey answer is rejected

Use the displayed ID for the **current question**. For multiple choices, separate IDs using `, ` (a comma and a space), such as `3a, 3d`.

### No gift suggestions appear

The selected interests, age range, and budget may not yield any gift with the required two interest matches. This does not necessarily mean the survey failed.

### JSON parsing error

Check for missing quotes, missing brackets or braces, trailing commas, or comments in an edited JSON file.

## Development direction

These are **planned ideas, not implemented features**:

- Adaptive, category-specific follow-up questions that narrow broad interests into specific gift preferences.
- More detailed gift and interest data for more precise recommendations.
- A graphical or web-based interface.
- Accounts and saved recipient profiles for friends and family.
- Birthday tracking and reminder emails containing suggested gifts.

The immediate goal is a reliable, usable first version before expanding the feature set.

## Learning context

Gift Idea Generator started as a beginner Python project after studying the fundamentals of the University of Helsinki Python MOOC. The project is intended to provide practical experience in writing and maintaining a real program rather than following step-by-step tutorial solutions.

Key concepts practiced include:

- Input validation and exception handling
- Loops and conditional logic
- Functions, return values, imports, and modules
- Lists, dictionaries, and nested data structures
- Reading JSON files
- Frequency counting with `collections.Counter`
- Matching and filtering data
- Git and GitHub version control

## Contributing and feedback

Feedback and bug reports are welcome through the repository's [GitHub Issues](https://github.com/neptune-the-bandit/gift-idea-generator/issues). Include the input that caused a problem, the expected behavior, and the actual result. Avoid including private details about real recipients.

## License

No license file was visible in the reviewed repository. Unless a license is added, the project should **not** be assumed to have an open-source reuse license. See [GitHub's guidance on licensing](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).
