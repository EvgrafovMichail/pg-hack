from typing import (
    Protocol,
    TypeVar,
)

from story_teller.data_models.core import (
    ComputitionResult,
    ResultCard,
)


ContraT = TypeVar("ContraT", contravariant=True)


class MetricComputer(Protocol[ContraT]):
    def compute(self, data: ContraT) -> ComputitionResult: ...


class Render(Protocol):
    def render(self, render_input: ComputitionResult) -> ResultCard: ...
