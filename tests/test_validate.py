from app.validate import check


def test_valid():
    assert check(True, "18 days", [1], 3)[0] == "ok"


def test_bad_source():
    assert check(True, "18 days", [9], 3)[0] == "unverified"


def test_not_found():
    assert check(False, "", [], 3)[0] == "not_found"
