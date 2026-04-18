import datetime
from dataclasses import dataclass
from typing import Self

import pandas as pd


@dataclass
class UserActivity:
    user_id: int
    course_id: int
    action: str
    timestamp: datetime.datetime

    @classmethod
    def from_pandas_series(cls, series: pd.Series) -> Self:
        try:
            timestamp = datetime.datetime.fromisoformat(series.loc["created_at"])

        except (TypeError, ValueError):
            raise ValueError(
                "timestamp column must contain ISO format timestamp string"
            ) from None

        return cls(
            user_id=series.loc["user_id"],
            course_id=series.loc["users_course_id"],
            action=series.loc["action"],
            timestamp=timestamp,
        )
