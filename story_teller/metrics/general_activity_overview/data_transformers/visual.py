from collections.abc import Sequence
from typing import (
    Callable,
    TypeVar,
)

from story_teller.metrics.computers import (
    convert_timestamp_to_str,
    count_records_with_same_key,
)
from story_teller.metrics.data_models import VisualRenderInput
from story_teller.metrics.general_activity_overview.data_models import (
    UserActivity,
)
from story_teller.metrics.general_activity_overview.enumerations import (
    MetricName,
)
from story_teller.metrics.utils import register


T = TypeVar("T")


_metric_name_to_transformer_visual: dict[
    MetricName, Callable[[Sequence[UserActivity]], VisualRenderInput]
] = {}


@register(
    name=MetricName.COURSE_STAT,
    registry=_metric_name_to_transformer_visual,
)
def transform_activity_data_to_actions_amount_per_course_data(
    activity_data: Sequence[UserActivity],
) -> VisualRenderInput:
    return _transform_activity_data_to_grouped_counters_data(
        activity_data=activity_data,
        metric_name=MetricName.COURSE_STAT.value,
        get_key=lambda x: x.course_id,
    )


@register(
    name=MetricName.ACTION_STAT,
    registry=_metric_name_to_transformer_visual,
)
def transform_activity_data_to_action_type_counters_data(
    activity_data: Sequence[UserActivity],
) -> VisualRenderInput:
    return _transform_activity_data_to_grouped_counters_data(
        activity_data=activity_data,
        metric_name=MetricName.ACTION_STAT.value,
        get_key=lambda x: x.action,
    )


@register(
    name=MetricName.DATE_STAT,
    registry=_metric_name_to_transformer_visual,
)
def transform_activity_data_to_actions_amount_per_date_data(
    activity_data: Sequence[UserActivity],
) -> VisualRenderInput:
    return _transform_activity_data_to_grouped_counters_data(
        activity_data=activity_data,
        metric_name=MetricName.DATE_STAT.value,
        get_key=lambda x: convert_timestamp_to_str(x.timestamp),
    )


def _transform_activity_data_to_grouped_counters_data(
    activity_data: Sequence[UserActivity],
    metric_name: str,
    get_key: Callable[[UserActivity], T],
) -> VisualRenderInput:
    key_to_counter = count_records_with_same_key(
        items=activity_data,
        get_key=get_key,
    )
    data_labels = list[str]()
    data_values = list[int]()

    for key, counter in sorted(
        key_to_counter.items(),
        key=lambda x: x[-1],
        reverse=True,
    ):
        data_labels.append(str(key))
        data_values.append(counter)

    return VisualRenderInput(
        metric_name=metric_name,
        data_labels=data_labels,
        data_values=data_values,
    )
