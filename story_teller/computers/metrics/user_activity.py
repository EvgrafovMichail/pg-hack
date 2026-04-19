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
from story_teller.story_teller import Computer


T = TypeVar("T", bound=Hashable)

LABEL_KEY: Final[str] = "key"
LABEL_COUNTER: Final[str] = "counter"

METRIC_NAME_TO_COMPUTER = dict[MetricID, Computer[Sequence[UserActivity]]]()


class _MaxCounterBasedMetricComputer:
    @classmethod
    def compute_metric_result(
        cls,
        metric_id: MetricID,
        data: Sequence[UserActivity],
        get_key: Callable[[UserActivity], T],
        description_template: str,
    ) -> ComputitionResult:
        values = cls._get_computition_values_for_pair_with_max_counter(
            data=data,
            get_key=get_key,
        )

        return ComputitionResult(
            id=metric_id.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.TEXT,
            values=values,
            description_template=description_template if values else "",
        )

    @staticmethod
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


class _StatBasedMetricComputer:
    @classmethod
    def compute_metric_result(
        cls,
        metric_id: MetricID,
        data: Sequence[UserActivity],
        get_key: Callable[[UserActivity], T],
    ) -> ComputitionResult:
        values = cls._get_computition_values_for_grouped_counters_data(
            data=data,
            get_key=get_key,
        )

        return ComputitionResult(
            id=metric_id.value,
            result_type=ResultType.METRIC,
            content_type=ContentType.VISUAL,
            values=values,
            description_template="",
        )

    @staticmethod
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
class ActionTypeStatMetricComputer(_StatBasedMetricComputer):
    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.ACTION_TYPE_STAT,
            data=data,
            get_key=lambda x: x.action,
        )


@register(name=MetricID.ACTION_MOST_POPULAR, registry=METRIC_NAME_TO_COMPUTER)
class ActionMostPopularMetricComputer(_MaxCounterBasedMetricComputer):
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Кажется, мы знаем, что тебе нравится в учебе больше всего!\n"
        "Ровно столько раз ты выполнил(а) действие "
        f"'%({LABEL_KEY})s': %({LABEL_COUNTER})s"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.ACTION_MOST_POPULAR,
            data=data,
            get_key=lambda x: x.action,
            description_template=cls.DESCRIPTION_TEMPLATE,
        )


@register(name=MetricID.COURSE_ACTIVITY_STAT, registry=METRIC_NAME_TO_COMPUTER)
class CourseActivityStatMetricComputer(_StatBasedMetricComputer):
    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.COURSE_ACTIVITY_STAT,
            data=data,
            get_key=lambda x: x.course_id,
        )


@register(name=MetricID.COURSE_MOST_ACTIVE, registry=METRIC_NAME_TO_COMPUTER)
class CourseMostActiveMetricComputer(_MaxCounterBasedMetricComputer):
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Похоже у тебя есть любимчик!\n"
        "За прошедший период ты проявлял(а) особенную активность на курсе"
        f" '%({LABEL_KEY})s'.\nРовно столько раз ты работал(а)"
        f" с материалами этого курса: %({LABEL_COUNTER})s."
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.COURSE_MOST_ACTIVE,
            data=data,
            get_key=lambda x: x.course_id,
            description_template=cls.DESCRIPTION_TEMPLATE,
        )


@register(name=MetricID.DATE_ACTIVITY_STAT, registry=METRIC_NAME_TO_COMPUTER)
class DateActivityStatMetricComputer(_StatBasedMetricComputer):
    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.DATE_ACTIVITY_STAT,
            data=data,
            get_key=lambda x: convert_timestamp_to_str(x.timestamp),
        )


@register(name=MetricID.DATE_MOST_ACTIVE, registry=METRIC_NAME_TO_COMPUTER)
class DateMostActiveMetricComputer(_MaxCounterBasedMetricComputer):
    DESCRIPTION_TEMPLATE: Final[str] = (
        f"%({LABEL_KEY})s - твой день силы! В этот день "
        "ты проявил(а) особенную активность.\nРовно столько раз ты "
        f"взаимодействовал(а) с платформой в этот день: %({LABEL_COUNTER})s"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_metric_result(
            metric_id=MetricID.DATE_MOST_ACTIVE,
            data=data,
            get_key=lambda x: convert_timestamp_to_str(x.timestamp),
            description_template=cls.DESCRIPTION_TEMPLATE,
        )
