from collections.abc import (
    Hashable,
    MutableMapping,
)
from typing import (
    Callable,
    ParamSpec,
    TypeVar,
)


P = ParamSpec("P")
R = TypeVar("R")
T = TypeVar("T", bound=Hashable)


def register(
    name: T,
    registry: MutableMapping[T, Callable[P, R]],
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def registrate_callable(func: Callable[P, R]) -> Callable[P, R]:
        if name in registry:
            raise KeyError(f"object with name {name!r} was already registrated")

        registry[name] = func
        return func

    return registrate_callable
