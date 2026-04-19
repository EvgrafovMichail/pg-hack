from collections.abc import (
    Hashable,
    MutableMapping,
)
from typing import (
    Callable,
    TypeVar,
)


K = TypeVar("K", bound=Hashable)
T = TypeVar("T")


def register(
    name: K,
    registry: MutableMapping[K, T],
) -> Callable[[T], T]:
    def registrate_object(obj: T) -> T:
        if name in registry:
            raise KeyError(f"object with name {name!r} was already registrated")

        registry[name] = obj
        return obj

    return registrate_object
