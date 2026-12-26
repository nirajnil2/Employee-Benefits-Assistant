NOT_FOUND = "I could not find this in the policy documents. Please contact HR."


def check(found: bool, answer: str, sources: list[int], n_chunks: int):
    """Return (status, answer, valid_sources)."""
    valid = [s for s in sources if 1 <= s <= n_chunks]
    if not found:
        return "not_found", NOT_FOUND, []
    if not answer.strip() or not valid or len(valid) != len(sources):
        return "unverified", "I could not verify an answer. Please contact HR.", []
    return "ok", answer, valid
