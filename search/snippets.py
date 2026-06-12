import re
from config import SNIPPET_SIZE
from utils.text import normalize_text

# ----------------------------
# EXTRACT SEARCHABLE TERMS
# ----------------------------

def extract_terms(query: str):

    if not query:
        return []

    phrases = re.findall(r'"([^"]+)"', query)

    temp = re.sub(r'"([^"]+)"', "", query)
    tokens = temp.split()

    terms = []

    for token in tokens:
        if token.upper() in ("AND", "OR"):
            continue

        terms.append(token)

    terms.extend(phrases)

    return [term.lower() for term in terms]

# ----------------------------
# FIND POSITION OF MATCHES
# ----------------------------

def find_matches(text, terms):

    text_normalized = normalize_text(text)
    matches = []

    for term in terms:

        pattern = re.compile(
            rf"\b{re.escape(term)}\b",
            re.IGNORECASE
        )

        for match in pattern.finditer(text_normalized):
            matches.append(
                (match.start(), match.end())
            )

    matches.sort()
    return matches

# ----------------------------
# BUILD SNIPPETS
# ----------------------------

def build_snippets(text, query, max_snippets=3):

    terms = extract_terms(query)
    if not terms:
        return []

    matches = find_matches(text, terms)

    if not matches:
        return []

    snippets = []
    used_ranges = []

    for start, end in matches:

        if any(abs(start - u[0]) < 100 for u in used_ranges):
            continue

        context_start = max(0, start - SNIPPET_SIZE)
        context_end = min(len(text), end + SNIPPET_SIZE)

        snippet = text[context_start:context_end]

        snippet = highlight_terms(snippet, terms)

        snippets.append(snippet)
        used_ranges.append((start, end))

        if len(snippets) >= max_snippets:
            break

    return snippets

def replacer(match):
    return (
        f"<mark>{match.group(0)}</mark>"
    )

# ----------------------------
# HIGHLIGHTS TERMS
# ----------------------------

def highlight_terms(text, terms):

    def accent_flexible_pattern(term):

        replacements = {
            "a": "[aá]",
            "e": "[eé]",
            "i": "[ií]",
            "o": "[oó]",
            "u": "[uúü]",
            "n": "[nñ]",
        }

        pattern = ""

        for char in term.lower():
            pattern += replacements.get(
                char,
                re.escape(char)
            )

        return pattern

    for term in sorted(terms, key=len, reverse=True):

        pattern = re.compile(
            rf"\b{accent_flexible_pattern(term)}\b",
            re.IGNORECASE
        )

        text = pattern.sub(replacer, text)

    return text