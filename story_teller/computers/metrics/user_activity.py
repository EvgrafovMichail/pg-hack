from collections.abc import (
    Hashable,
    Sequence,
)
from typing import (
    Callable,
    Final,
    TypeVar,
)

from story_teller.computers.common import (
    convert_timestamp_to_str,
    count_records_with_same_key,
    get_pair_with_max_value,
)
from story_teller.computers.utils import register
from story_teller.data_models.core import (
    ComputitionResult,
    ComputitionResultValue,
)
from story_teller.data_models.user_activity import UserActivity
from story_teller.enumerations import (
    ContentType,
    MetricID,
    ResultType,
)
from story_teller.story_teller import MetricComputer


T = TypeVar("T", bound=Hashable)

LABEL_KEY: Final[str] = "key"
LABEL_COUNTER: Final[str] = "counter"

METRIC_NAME_TO_COMPUTER = dict[MetricID, MetricComputer[Sequence[UserActivity]]]()


@register(name=MetricID.ACTIONS_DONE, registry=METRIC_NAME_TO_COMPUTER)
class ActionsDoneMetricComputer:
    METRIC_LABEL: Final[str] = "actions_done"

    DESCRIPTION_FULL: Final[str] = (
        "За прошедший период ты взаимодействовал(а) с платформой столько "
        f"раз: %({METRIC_LABEL})s!\nКаждый шаг приближает тебя к цели. "
        "Продолжай в том же духе, а мы всегда рядом, чтобы помочь!"
    )
    DESCRIPTION_EMPTY: Final[str] = "Похоже, вы были неактивны в последнее время"

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return ComputitionResult(
            id=MetricID.ACTIONS_DONE.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.TEXT,
            values=[
                ComputitionResultValue(
                    label=cls.METRIC_LABEL,
                    value=len(data),
                ),
            ],
            description_template=cls._get_description_template(data),
        )

    @classmethod
    def _get_description_template(cls, data: Sequence[UserActivity]) -> str:
        if data:
            return cls.DESCRIPTION_FULL

        return cls.DESCRIPTION_EMPTY


@register(name=MetricID.ACTION_TYPE_STAT, registry=METRIC_NAME_TO_COMPUTER)
class ActionTypeStatMetricComputer:
    @staticmethod
    def compute(data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_grouped_counters_data(
            data=data,
            get_key=lambda x: x.action,
        )

        return ComputitionResult(
            id=MetricID.ACTION_TYPE_STAT.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.VISUAL,
            values=values,
            description_template="",
        )


@register(name=MetricID.ACTION_MOST_POPULAR, registry=METRIC_NAME_TO_COMPUTER)
class ActionMostPopularMetricComputer:
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Кажется, мы знаем, что тебе нравится в учебе больше всего!\n"
        "Ровно столько раз ты выполнил(а) действие "
        f"'%({LABEL_KEY})s': %({LABEL_COUNTER})s"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_pair_with_max_counter(
            data=data,
            get_key=lambda x: x.action,
        )

        return ComputitionResult(
            id=MetricID.ACTION_MOST_POPULAR.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.TEXT,
            values=values,
            description_template=cls.DESCRIPTION_TEMPLATE if values else "",
        )


@register(name=MetricID.COURSE_ACTIVITY_STAT, registry=METRIC_NAME_TO_COMPUTER)
class CourseActivityStatMetricComputer:
    @staticmethod
    def compute(data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_grouped_counters_data(
            data=data,
            get_key=lambda x: x.course_id,
        )

        return ComputitionResult(
            id=MetricID.COURSE_ACTIVITY_STAT.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.VISUAL,
            values=values,
            description_template="",
        )


@register(name=MetricID.COURSE_MOST_ACTIVE, registry=METRIC_NAME_TO_COMPUTER)
class CourseMostActiveMetricComputer:
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Похоже у тебя есть любимчик!\n"
        "За прошедший период ты проявлял(а) особенную активность на курсе"
        f" '%({LABEL_KEY})s'.\nРовно столько раз ты работал(а)"
        f" с материалами этого курса: %({LABEL_COUNTER})s."
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_pair_with_max_counter(
            data=data,
            get_key=lambda x: x.course_id,
        )

        return ComputitionResult(
            id=MetricID.ACTION_MOST_POPULAR.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.TEXT,
            values=values,
            description_template=cls.DESCRIPTION_TEMPLATE if values else "",
        )


@register(name=MetricID.DATE_ACTIVITY_STAT, registry=METRIC_NAME_TO_COMPUTER)
class DateActivityStatMetricComputer:
    @staticmethod
    def compute(data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_grouped_counters_data(
            data=data,
            get_key=lambda x: convert_timestamp_to_str(x.timestamp),
        )

        return ComputitionResult(
            id=MetricID.DATE_ACTIVITY_STAT.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.VISUAL,
            values=values,
            description_template="",
        )


@register(name=MetricID.DATE_MOST_ACTIVE, registry=METRIC_NAME_TO_COMPUTER)
class DateMostActiveMetricComputer:
    DESCRIPTION_TEMPLATE: Final[str] = (
        f"%({LABEL_KEY})s - твой день силы! В этот день "
        "ты проявил(а) особенную активность.\nРовно столько раз ты "
        f"взаимодействовал(а) с платформой в этот день: %({LABEL_COUNTER})s"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        values = _get_computition_values_for_pair_with_max_counter(
            data=data,
            get_key=lambda x: convert_timestamp_to_str(x.timestamp),
        )

        return ComputitionResult(
            id=MetricID.ACTION_MOST_POPULAR.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.TEXT,
            values=values,
            description_template=cls.DESCRIPTION_TEMPLATE if values else "",
        )


def _get_computition_values_for_pair_with_max_counter(
    data: Sequence[UserActivity],
    get_key: Callable[[UserActivity], T],
) -> list[ComputitionResultValue]:
    if not data:
        return []

    key_to_counter = count_records_with_same_key(
        items=data,
        get_key=get_key,
    )
    key, counter = get_pair_with_max_value(key_to_counter)  # type: ignore

    return [
        ComputitionResultValue(
            label=LABEL_KEY,
            value=key,
        ),
        ComputitionResultValue(
            label=LABEL_COUNTER,
            value=counter,
        ),
    ]


def _get_computition_values_for_grouped_counters_data(
    data: Sequence[UserActivity],
    get_key: Callable[[UserActivity], T],
) -> list[ComputitionResultValue]:
    if not data:
        return []

    key_to_counter = count_records_with_same_key(
        items=data,
        get_key=get_key,
    )
    computition_values = list[ComputitionResultValue]()

    for key, counter in sorted(
        key_to_counter.items(),
        key=lambda x: x[-1],
        reverse=True,
    ):
        computition_value = ComputitionResultValue(
            label=str(key),
            value=counter,
        )
        computition_values.append(computition_value)

    return computition_values
