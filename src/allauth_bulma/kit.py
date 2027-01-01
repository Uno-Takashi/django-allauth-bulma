"""What is particular to Bulma."""

from collections.abc import Callable
from typing import Any

# Option: its default and the values that it can have
OPTIONS: dict[str, tuple[Any, tuple[str, ...]]] = {}

# The class of a form field, by `kind` in the template tags
WIDGETS = {
    "text": "input",
    "file": "input",
    "textarea": "textarea",
    "invalid": "is-danger",
}


def stylesheet(option: Callable[[str], Any]) -> str:
    return "allauth_bulma/css/bulma.css"
