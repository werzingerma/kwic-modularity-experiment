"""Three implementations of a key word in context index."""

from . import hidden, monolithic, procedural

designs = {"A": monolithic.kwic, "B": procedural.kwic, "C": hidden.kwic}
