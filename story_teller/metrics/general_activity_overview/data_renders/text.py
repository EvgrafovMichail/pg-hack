from typing import Callable

from story_teller.metrics.data_models import (
    MetricCard,
    TextRenderInput,
)
from story_teller.metrics.general_activity_overview.enumerations import (
    MetricName,
)
from story_teller.metrics.utils import register


_metric_name_to_render_text: dict[
    MetricName, Callable[[TextRenderInput], MetricCard]
] = {}


@register(
    name=MetricName.ACTIONS_GENERAL,
    registry=_metric_name_to_render_text,
)
def render_actions_amount_metric(render_input: TextRenderInput) -> MetricCard:
    if render_input.data_value == 0:
        return MetricCard(
            metric_name=render_input.metric_name,
            text="Похоже, вы были неактивны в последнее время",
        )

    return MetricCard(
        metric_name=render_input.metric_name,
        text=(
            "За прошедший период ты взаимодействовал(а) с платформой столько "
            f"раз: {render_input.data_value}!\n"
            "Каждый шаг приближает тебя к цели. Продолжай в том же духе, а мы"
            " всегда рядом, чтобы помочь!"
        ),
    )


@register(
    name=MetricName.COURSE_WITH_MOST_ACTIONS,
    registry=_metric_name_to_render_text,
)
def render_course_with_most_actions_metric(
    render_input: TextRenderInput,
) -> MetricCard:
    if render_input.data_value == 0:
        return MetricCard(
            metric_name=render_input.metric_name,
            text="",
        )

    return MetricCard(
        metric_name=render_input.metric_name,
        text=(
            "Похоже у тебя есть любимчик!\n"
            "За прошедший период ты проявлял(а) особенную активность на курсе"
            f" {render_input.data_label!r}.\nРовно столько раз ты работал(а)"
            f" с материалами этого курса: {render_input.data_value}."
        ),
    )


@register(
    name=MetricName.MOST_POPULAR_ACTION,
    registry=_metric_name_to_render_text,
)
def render_most_popular_action_metric(
    render_input: TextRenderInput,
) -> MetricCard:
    if render_input.data_value == 0:
        return MetricCard(
            metric_name=render_input.metric_name,
            text="",
        )

    return MetricCard(
        metric_name=render_input.metric_name,
        text=(
            "Кажется, мы знаем, что тебе нравится в учебе больше всего!\n"
            "Ровно столько раз ты выполнил(а) действие "
            f"{render_input.data_label!r}: {render_input.data_value}"
        ),
    )


@register(
    name=MetricName.MOST_ACTIVE_DAY,
    registry=_metric_name_to_render_text,
)
def render_most_active_day_metric(render_input: TextRenderInput) -> MetricCard:
    if render_input.data_value == 0:
        return MetricCard(
            metric_name=render_input.metric_name,
            text="",
        )

    return MetricCard(
        metric_name=render_input.metric_name,
        text=(
            f"{render_input.data_label!r} - твой день силы! В этот день "
            "ты проявил(а) особенную активность.\nРовно столько раз ты "
            f"взаимодействовал(а) с платформой в этот день: {render_input.data_value}"
        ),
    )
