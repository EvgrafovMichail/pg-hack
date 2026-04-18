from typing import (
    Any,
    Callable,
)

from story_teller.metrics.data_models import MetricCard
from story_teller.metrics.general_activity_overview.data_transformers.text import (
    _metric_name_to_transformer_text,
)
from story_teller.metrics.general_activity_overview.data_transformers.visual import (
    _metric_name_to_transformer_visual,
)
from story_teller.metrics.general_activity_overview.enumerations import MetricName


METRIC_NAME_TO_TRANSFORMER = dict[MetricName, Callable[[Any], MetricCard]]()
METRIC_NAME_TO_TRANSFORMER.update(_metric_name_to_transformer_text)  # type: ignore
METRIC_NAME_TO_TRANSFORMER.update(_metric_name_to_transformer_visual)  # type: ignore
