from collections.abc import Sequence
from typing import (
    Callable,
    Final,
    TypeVar,
)

from story_teller.metrics.computers import (
    count_records_with_same_key,
    get_pair_with_max_value,
)
from story_teller.metrics.data_models import TextRenderInput
from story_teller.metrics.general_activity_overview.data_models import (
    UserActivity,
)
from story_teller.metrics.general_activity_overview.enumerations import (
    MetricName,
)
from story_teller.metrics.utils import register


DATE_FORMAT: Final[str] = "%Y-%m-%d"
T = TypeVar("T")


_metric_name_to_transformer_text: dict[
    MetricName, Callable[[Sequence[UserActivity]], TextRenderInput]
] = {}


@register(
    name=MetricName.ACTIONS_GENERAL,
    registry=_metric_name_to_transformer_text,
)
def transform_activity_data_to_actions_amount_data(
    activity_data: Sequence[UserActivity],
) -> TextRenderInput:
    return TextRenderInput(
        metric_name=MetricName.ACTIONS_GENERAL.value,
        data_label="",
        data_value=len(activity_data),
    )


@register(
    name=MetricName.COURSE_WITH_MOST_ACTIONS,
    registry=_metric_name_to_transformer_text,
)
def transform_activity_data_to_course_data_with_most_actions(
    activity_data: Sequence[UserActivity],
) -> TextRenderInput:
    return _transform_activity_data_to_data_with_max_counter(
        activity_data=activity_data,
        metric_name=MetricName.COURSE_WITH_MOST_ACTIONS.value,
        get_key=lambda x: x.course_id,
    )


@register(
    name=MetricName.MOST_POPULAR_ACTION,
    registry=_metric_name_to_transformer_text,
)
def transform_activity_data_to_most_popular_action_data(
    activity_data: Sequence[UserActivity],
) -> TextRenderInput:
    return _transform_activity_data_to_data_with_max_counter(
        activity_data=activity_data,
        metric_name=MetricName.MOST_POPULAR_ACTION.value,
        get_key=lambda x: x.action,
    )


@register(
    name=MetricName.MOST_ACTIVE_DAY,
    registry=_metric_name_to_transformer_text,
)
def transform_activity_data_to_most_active_day_data(
    activity_data: Sequence[UserActivity],
) -> TextRenderInput:
    return _transform_activity_data_to_data_with_max_counter(
        activity_data=activity_data,
        metric_name=MetricName.MOST_ACTIVE_DAY.value,
        get_key=lambda x: x.timestamp.strftime(DATE_FORMAT),
    )


def _transform_activity_data_to_data_with_max_counter(
    activity_data: Sequence[UserActivity],
    metric_name: str,
    get_key: Callable[[UserActivity], T],
) -> TextRenderInput:
    key_to_counter = count_records_with_same_key(
        items=activity_data,
        get_key=get_key,
    )
    key, counter = get_pair_with_max_value(key_to_counter)  # type: ignore

    return TextRenderInput(
        metric_name=metric_name,
        data_label=str(key) if key is not None else "",
        data_value=counter if counter is not None else 0,
    )
