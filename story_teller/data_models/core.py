from collections.abc import Sequence
from dataclasses import (
    asdict,
    dataclass,
)
from typing import Any

from story_teller.enumerations import (
    ContentType,
    ResultType,
)


@dataclass
class ComputitionResultValue:
    label: str
    value: Any


@dataclass
class ComputitionResult:
    id: str
    result_type: ResultType
    content_type: ContentType
    values: Sequence[ComputitionResultValue]
    description_template: str

    def __bool__(self) -> bool:
        return bool(self.values or self.description_template)


@dataclass
class ResultCard:
    id: str
    type: str
    text: str = ""
    image_path: str = ""

    def __bool__(self) -> bool:
        return bool(self.text or self.image_path)

    def __str__(self) -> str:
        components: list[str] = [f"\033[1m{self.id}\033[0;0m"]

        if self.text:
            components.append(f"text:\n{self.text}")

        if self.image_path:
            components.append(f"image_path:\n{self.image_path}")

        return "\n\n".join(components)

    def to_dict(self) -> dict[str, str]:
        return asdict(self)
