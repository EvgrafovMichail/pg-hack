from typing import (
    Any,
    Callable,
)

from story_teller.metrics.data_models import MetricCard
from story_teller.metrics.general_activity_overview.data_renders.text import (
    _metric_name_to_render_text,
)
from story_teller.metrics.general_activity_overview.data_renders.visual import (
    _metric_name_to_render_visual,
)
from story_teller.metrics.general_activity_overview.enumerations import MetricName


METRIC_NAME_TO_RENDER = dict[MetricName, Callable[[Any], MetricCard]]()
METRIC_NAME_TO_RENDER.update(_metric_name_to_render_text)
METRIC_NAME_TO_RENDER.update(_metric_name_to_render_visual)
