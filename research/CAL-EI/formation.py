"""Illustrative arithmetic only. No model calls or measured outcomes."""


def contrasts(ld, li, dd, di):
    """Inputs are changes in selective spending, expressed in percentage points."""
    return ld - dd, dd - di, ld - li, (ld - dd) - (li - di)


def verify_records():
    linked = dict(a="010", b="111", c="100", d="001")
    dispersed = ("a0 b1 c1 d0", "c0 a1 d0 b1", "b1 d1 a0 c0")
    columns = [dict(item for item in column.split()) for column in dispersed]
    assert all(set(c) == set(linked) for c in columns)
    assert linked == {key: "".join(c[key] for c in columns) for key in linked}
    assert {key for key, (s, r, t) in linked.items() if s != r} == {"a", "c"}
    assert {key for key, (s, r, t) in linked.items() if s != t} == {"c", "d"}


if __name__ == "__main__":
    verify_records()
    print("Illustrations only, percentage points")
    print("case: exposure_direct, route_dispersed, route_linked, interaction")
    for name, values, expected in [
        ("worked", (30, 18, 10, 3), (20, 7, 12, 5)),
        ("route only", (12, 2, 12, 2), (0, 10, 10, 0)),
        ("exposure only", (20, 20, 5, 5), (15, 0, 0, 0)),
        ("no change", (0, 0, 0, 0), (0, 0, 0, 0)),
    ]:
        result = contrasts(*values)
        assert result == expected
        print(name, result)
