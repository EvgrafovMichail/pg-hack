import pathlib
from collections.abc import Sequence
from typing import Callable
from uuid import uuid4

import matplotlib.pyplot as plt

from story_teller.metrics.data_models import (
    MetricCard,
    VisualRenderInput,
)
from story_teller.metrics.general_activity_overview.enumerations import (
    MetricName,
)


def render_activity_bar_diagram(
    render_input: VisualRenderInput,
) -> MetricCard:
    if len(render_input.data_values) <= 1:
        return MetricCard(metric_name=render_input.metric_name)

    image_path = _create_activity_bar_diagram(
        actions_amount=render_input.data_values,
        labels=render_input.data_labels,
    )
    return MetricCard(
        metric_name=render_input.metric_name,
        image_path=image_path,
    )


_metric_name_to_render_visual: dict[
    MetricName, Callable[[VisualRenderInput], MetricCard]
] = {
    MetricName.COURSE_STAT: render_activity_bar_diagram,
    MetricName.ACTION_STAT: render_activity_bar_diagram,
    MetricName.DATE_STAT: render_activity_bar_diagram,
}


def _create_activity_bar_diagram(
    actions_amount: Sequence[float],
    labels: Sequence[str],
) -> str:
    figure, axis = plt.subplots(figsize=(16, 9))
    _build_activity_bar_diagram(
        axis=axis,
        actions_amount=actions_amount,
        labels=labels,
    )

    path_to_image = _get_path_to_image()
    figure.savefig(path_to_image, bbox_inches="tight")

    return path_to_image


def _build_activity_bar_diagram(
    axis: plt.Axes,
    actions_amount: Sequence[float],
    labels: Sequence[str],
) -> None:
    positions = list(range(len(actions_amount)))

    axis.set_ylabel(
        "количество действий",
        fontsize=15,
        fontweight="bold",
        c="dimgray",
    )
    axis.set_xticks(positions, labels, rotation=90)
    axis.bar(
        positions,
        actions_amount,
        width=0.4,
        color="cornflowerblue",
        edgecolor="b",
    )
    axis.grid(True)


def _get_path_to_image(
    path_to_image_folder: pathlib.Path = pathlib.Path.cwd(),
) -> str:
    path_to_image_folder = path_to_image_folder / "images"
    path_to_image_folder.mkdir(parents=True, exist_ok=True)

    file_uuid = uuid4()
    filename = f"{file_uuid}.png"
    path_to_image = path_to_image_folder / filename

    return str(path_to_image.absolute())
