"""Resolve current and legacy metadata column names in evaluation CSVs."""


def select_column(fieldnames: list[str] | None, requested: str | None, *defaults: str) -> str:
    choices = (requested,) if requested else defaults
    for column in choices:
        if fieldnames and column in fieldnames:
            return column
    raise ValueError(f"Expected CSV column {' or '.join(repr(column) for column in choices)}")
