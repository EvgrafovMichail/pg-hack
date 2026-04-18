import datetime
from collections import defaultdict
from collections.abc import (
    Hashable,
    Mapping,
    Sequence,
)
from typing import (
    Callable,
    Final,
    Optional,
    TypeVar,
)


DATE_FORMAT: Final[str] = "%Y-%m-%d"

D = TypeVar("D")
K = TypeVar("K", bound=Hashable)


def count_records_with_same_key(
    items: Sequence[D],
    get_key: Callable[[D], K],
) -> dict[K, int]:
    key_to_counter = defaultdict[K, int](int)

    for item in items:
        key = get_key(item)
        key_to_counter[key] += 1

    return dict(key_to_counter)


def get_pair_with_max_value(
    key_to_counter: Mapping[K, int],
) -> tuple[Optional[K], Optional[int]]:
    if not key_to_counter:
        return None, None

    key_with_max_counter = max(key_to_counter, key=lambda x: key_to_counter[x])
    return key_with_max_counter, key_to_counter[key_with_max_counter]


def convert_timestamp_to_str(timestamp: datetime.datetime) -> str:
    return timestamp.strftime(DATE_FORMAT)
