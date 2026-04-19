import pathlib
from collections.abc import Sequence
from uuid import uuid4

import matplotlib.pyplot as plt

from story_teller.data_models.core import (
    ComputitionResult,
    ComputitionResultValue,
    ResultCard,
)


class VisualRender:
    @classmethod
    def render(cls, render_input: ComputitionResult) -> ResultCard:
        if len(render_input.values) <= 1:
            return ResultCard(
                id=render_input.id,
                type=render_input.result_type.value,
            )

        figure = cls._render_bar_diagram(render_input)
        path_to_image = cls._save_diagram_as_png_image(figure)

        return ResultCard(
            id=render_input.id,
            type=render_input.result_type.value,
            image_path=path_to_image,
        )

    @classmethod
    def _render_bar_diagram(cls, render_input: ComputitionResult) -> plt.Figure:
        labels, values = cls._split_computed_values_to_labels_and_values_sequences(
            computed_values=render_input.values,
        )
        positions = list(range(len(values)))
        figure, axis = plt.subplots(figsize=(16, 9))

        axis.set_ylabel(
            "количество действий",
            fontsize=15,
            fontweight="bold",
            c="dimgray",
        )
        axis.set_xticks(positions, labels, rotation=90)
        axis.bar(
            positions,
            values,
            width=0.4,
            color="cornflowerblue",
            edgecolor="b",
        )
        axis.grid(True)

        return figure

    @staticmethod
    def _split_computed_values_to_labels_and_values_sequences(
        computed_values: Sequence[ComputitionResultValue],
    ) -> tuple[list[str], list[float]]:
        labels = list[str]()
        values = list[float]()

        for computed_value in computed_values:
            labels.append(computed_value.label)
            values.append(float(computed_value.value))

        return labels, values

    @staticmethod
    def _save_diagram_as_png_image(
        figure: plt.Figure,
        path_to_image_folder: pathlib.Path = pathlib.Path.cwd(),
    ) -> str:
        path_to_image_folder = path_to_image_folder / "images"
        path_to_image_folder.mkdir(parents=True, exist_ok=True)

        file_uuid = uuid4()
        filename = f"{file_uuid}.png"
        path_to_image = str((path_to_image_folder / filename).absolute())
        figure.savefig(path_to_image, bbox_inches="tight")

        return path_to_image
