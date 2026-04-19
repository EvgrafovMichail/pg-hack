from typing import Final

from story_teller.data_models.core import (
    ComputitionResult,
    ResultCard,
)
from story_teller.enumerations import ContentType
from story_teller.renders.text_render import TextRender
from story_teller.renders.visual_render import VisualRender
from story_teller.story_teller import Render


__all__ = [
    "CONTENT_TYPE_TO_RENDER",
    "TextRender",
    "VisualRender",
    "UniversalRender",
]


CONTENT_TYPE_TO_RENDER: Final[dict[ContentType, Render]] = {
    ContentType.TEXT: TextRender,
    ContentType.VISUAL: VisualRender,
}


class UniversalRender:
    @staticmethod
    def render(render_input: ComputitionResult) -> ResultCard:
        if render_input.content_type not in CONTENT_TYPE_TO_RENDER:
            raise NotImplementedError(
                "there is no render for result with given content "
                f"type: {render_input.content_type.value}"
            )

        render = CONTENT_TYPE_TO_RENDER[render_input.content_type]
        return render.render(render_input)
