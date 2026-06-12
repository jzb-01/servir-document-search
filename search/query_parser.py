import re

# ----------------------------
# BUILD QUERY
# ----------------------------

def build_fts_query(user_query: str) -> str:

    if not user_query or not user_query.strip():
        raise ValueError("Empty query")

    query = user_query.strip()

    if query.count('"') % 2 != 0:
        raise ValueError("Missing closing quotation mark")

    if "(" in query or ")" in query:
        raise ValueError("Parentheses are not supported")

    phrase_pattern = r'"([^"]+)"'
    phrases = re.findall(phrase_pattern, query)

    for phrase in phrases:
        if not phrase.strip():
            raise ValueError("Empty phrase")

    # Replace phrases with placeholders so we don't split them
    for i, phrase in enumerate(phrases):
        query = query.replace(
            f'"{phrase}"',
            f"__PHRASE_{i}__"
        )

    tokens = query.split()

    result = []

    for token in tokens:

        operator = token.upper()

        if operator in ("AND", "OR"):
            result.append(operator)
            continue

        phrase_match = re.fullmatch(
            r"__PHRASE_(\d+)__",
            token
        )

        if phrase_match:
            idx = int(phrase_match.group(1))
            result.append(f'"{phrases[idx]}"')
            continue

        result.append(token)

    if result and result[0] in ("AND", "OR"):
        raise ValueError(
            "Invalid query: cannot start with an operator"
        )

    if result and result[-1] in ("AND", "OR"):
        raise ValueError(
            "Invalid query: cannot end with an operator"
        )

    for i in range(len(result) - 1):
        if (
            result[i] in ("AND", "OR")
            and result[i + 1] in ("AND", "OR")
        ):
            raise ValueError(
                "Invalid query: consecutive operators"
            )

    final = []
    previous_was_operator = True

    for item in result:

        if item in ("AND", "OR"):
            final.append(item)
            previous_was_operator = True

        else:
            if not previous_was_operator:
                final.append("AND")

            final.append(item)
            previous_was_operator = False

    return " ".join(final)