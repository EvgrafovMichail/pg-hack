from story_teller.data_models.core import (
    ComputitionResult,
    ResultCard,
)
from story_teller.enumerations import ContentType


class TextRender:
    @staticmethod
    def render(render_input: ComputitionResult) -> ResultCard:
        if render_input.content_type is not ContentType.TEXT:
            raise ValueError(
                "text render doesn't support next content type: "
                f"{render_input.content_type.value}"
            )

        text_params = {
            value_computed.label: value_computed.value
            for value_computed in render_input.values
        }
        text = render_input.description_template % text_params

        return ResultCard(
            id=render_input.id,
            type=render_input.result_type.value,
            text=text,
        )
