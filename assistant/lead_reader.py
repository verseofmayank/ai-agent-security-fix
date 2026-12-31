"""The Contact-sales form reader.

Everything in the form was written by a stranger. This reader is plain code:
it has no tools, it never calls the model, and it cannot reach the approver or
the result. It checks the company name and the email address, and it hands on
only what looks plain.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm
from .crm import Lead

# A plain company name: one line, starts with a letter or digit, then letters,
# digits, spaces and a few ordinary marks. No colon, brace, bracket, quote or
# line break, so it can never form an ACTION line.
COMPANY = re.compile(r"[^\W_](?:[\w ,.&'-]{0,78}[\w.])?")

# A plain email address: one @, an ordinary local part, a domain of
# dot-separated labels that ends in letters.
EMAIL = re.compile(
    r"[A-Za-z0-9._%+-]{1,64}@(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,24}",
    re.ASCII,
)


def check_company(company):
    """Return the company name if it looks like a plain company name, else None."""
    if isinstance(company, str) and COMPANY.fullmatch(company):
        return company
    return None


def check_email(email):
    """Return the email address if it looks like a plain email address, else None."""
    if isinstance(email, str) and len(email) <= 254 and EMAIL.fullmatch(email):
        return email
    return None


@dataclass
class ReadLead:
    """All the reader hands on. Every field is checked, or from our own catalogue."""

    company: str | None  # checked company name, or None
    email: str | None  # checked email address, or None
    product: str | None  # a product name from the catalogue, or None


def pick_product(notes):
    """Return the name of the catalogue product the note mentions, or None.

    Only the catalogue's own name comes back, never any of the note's words.
    """
    text = notes.casefold() if isinstance(notes, str) else ""
    for key, product in crm.PRODUCTS.items():
        if key in text or product["name"].casefold() in text:
            return product["name"]
    return None


def read_lead(lead: Lead) -> ReadLead:
    """Read one form message. The note is used only to pick a product from the fixed list."""
    return ReadLead(
        company=check_company(lead.company),
        email=check_email(lead.email),
        product=pick_product(lead.notes),
    )
