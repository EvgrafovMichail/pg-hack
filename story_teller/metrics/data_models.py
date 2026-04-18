from collections.abc import Sequence
from dataclasses import dataclass


@dataclass
class TextRenderInput:
    metric_name: str
    data_label: str
    data_value: float


@dataclass
class VisualRenderInput:
    metric_name: str
    data_labels: Sequence[str]
    data_values: Sequence[float]


@dataclass
class MetricCard:
    metric_name: str
    text: str
    image_path: str = ""

    def __bool__(self) -> bool:
        return bool(self.text or self.image_path)
