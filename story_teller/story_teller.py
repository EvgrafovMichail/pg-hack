import datetime
from collections.abc import Mapping
from typing import (
    Generic,
    Optional,
    Protocol,
    TypeVar,
)

from story_teller.data_models.core import (
    ComputitionResult,
    ResultCard,
)
from story_teller.enumerations import (
    AchivementID,
    MetricID,
)


ContraT = TypeVar("ContraT", contravariant=True)
CovT = TypeVar("CovT", covariant=True)
T = TypeVar("T")


class DataLoader(Protocol[CovT]):
    def load_data(
        self,
        user_id: int,
        date_from: Optional[datetime.datetime] = None,
        date_to: Optional[datetime.datetime] = None,
    ) -> CovT: ...


class Computer(Protocol[ContraT]):
    def compute(self, data: ContraT) -> ComputitionResult: ...


class Render(Protocol):
    def render(self, render_input: ComputitionResult) -> ResultCard: ...


class StoryTeller(Generic[T]):
    _data_loader: DataLoader[T]
    _metric_id_to_computer: Mapping[MetricID, Computer[T]]
    _achivement_id_to_computer: Mapping[AchivementID, Computer[T]]
    _render: Render

    def __init__(
        self,
        data_loader: DataLoader[T],
        metric_id_to_computer: Mapping[MetricID, Computer[T]],
        achivement_id_to_computer: Mapping[AchivementID, Computer[T]],
        render: Render,
    ) -> None:
        self._data_loader = data_loader
        self._metric_id_to_computer = metric_id_to_computer
        self._achivement_id_to_computer = achivement_id_to_computer
        self._render = render

    def tell_results_story(
        self,
        user_id: int,
        date_from: Optional[datetime.datetime] = None,
        date_to: Optional[datetime.datetime] = None,
    ) -> list[ResultCard]:
        data = self._data_loader.load_data(
            user_id=user_id,
            date_from=date_from,
            date_to=date_to,
        )

        result_cards = self._compute_result_cards(
            data=data,
            computer_id_to_computer=self._metric_id_to_computer,
        )
        result_cards.extend(
            self._compute_result_cards(
                data=data,
                computer_id_to_computer=self._achivement_id_to_computer,
            )
        )

        return result_cards

    def _compute_result_cards(
        self,
        data: T,
        computer_id_to_computer: (
            Mapping[MetricID, Computer[T]] | Mapping[AchivementID, Computer[T]]
        ),
    ) -> list[ResultCard]:
        result_cards = list[ResultCard]()

        for computer in computer_id_to_computer.values():
            if not (computed_value := computer.compute(data)):
                continue

            if not (result_card := self._render.render(computed_value)):
                continue

            result_cards.append(result_card)

        return result_cards
