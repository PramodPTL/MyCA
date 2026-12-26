"""MyCA's notebook: what we want to find out, and where the answers are kept."""

import json
from pathlib import Path

ANSWERS_FILE = Path(__file__).parent / "my_answers.json"

# Everything MyCA may write down. The key is the name used in the saved file.
# The text tells the model what belongs there. To collect something new, add a line.
FIELDS = {
    "help_wanted": "What the user wants help with, in their own words",
    "year": "Which April-to-March year they are asking about",
    "age_group": "Under 60, 60 to 79, or 80 and above",
    "lived_in_india": "Whether they lived in India for most of that year",
    "income_sources": "Every way they earn: job, own business, freelancing, rent, interest, selling shares or property",
    "salary": "Yearly salary before anything is cut, if they have a job",
    "tax_already_cut": "Tax already cut by an employer, bank or client, or paid by them",
    "business_work": "What their business does, and whether it sells goods, services or both",
    "business_sales": "Total sales of the business in the year, before expenses",
    "business_expenses": "Rough yearly cost of running the business",
    "sells_outside_state": "Whether they sell to customers in other states, online or abroad",
    "gst_registered": "Whether the business already has a GST number (yes or no, not the number)",
    "other_income": "Yearly amounts from rent, interest, investments or anything else",
    "savings_and_costs": "Rent paid, home loan, insurance, retirement savings, donations",
}


def load_answers(path=ANSWERS_FILE):
    """Return the answers saved last time, or an empty dictionary."""
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_answer(answers, field, value, path=ANSWERS_FILE):
    """Write one answer into the dictionary and the file.

    A model can make mistakes, so we check what it sends before using it.
    """
    if field not in FIELDS:
        raise ValueError(f"Unknown field '{field}'. Use one of: {', '.join(FIELDS)}")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("The value must be some text.")

    answers[field] = value.strip()
    path.write_text(json.dumps(answers, indent=2, ensure_ascii=False), encoding="utf-8")


def format_answers(answers):
    """Turn the answers into text that is easy to read."""
    if not answers:
        return "Nothing noted yet."
    return "\n".join(f"- {field.replace('_', ' ')}: {value}" for field, value in answers.items())
