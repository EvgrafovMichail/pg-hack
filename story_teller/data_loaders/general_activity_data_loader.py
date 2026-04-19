import datetime
import pathlib
from typing import Optional

import pandas as pd
from pandas.errors import ParserError

from story_teller.exceptions import DataLoaderError
from story_teller.metrics.general_activity_overview.data_models import (
    UserActivity,
)


class GeneralActivityDataLoaderCSV:
    _dataframe: pd.DataFrame

    def __init__(self, path_to_csv: str | pathlib.Path) -> None:
        if isinstance(path_to_csv, str):
            path_to_csv = pathlib.Path(path_to_csv)

        self._dataframe = self._read_csv(path_to_csv=path_to_csv)

    def get_user_activity_data(
        self,
        user_id: int,
        date_from: Optional[datetime.datetime] = None,
        date_to: Optional[datetime.datetime] = None,
    ) -> list[UserActivity]:
        activity_data = list[UserActivity]()

        for _, series in self._dataframe.iterrows():
            activity_record = UserActivity.from_pandas_series(series)

            if (
                activity_record.user_id == user_id
                and self._does_activity_record_have_relevant_date(
                    activity_record=activity_record,
                    date_from=date_from,
                    date_to=date_to,
                )
            ):
                activity_data.append(activity_record)

        return activity_data

    @staticmethod
    def _read_csv(path_to_csv: pathlib.Path) -> pd.DataFrame:
        if not path_to_csv.exists():
            raise DataLoaderError(
                f"looks like file with data doesn't exist: {path_to_csv}"
            )

        try:
            return pd.read_csv(path_to_csv)

        except ParserError:
            raise DataLoaderError(
                f"fail to parse CSV file; check that file {path_to_csv} "
                "is a correct ';' separated CSV file"
            ) from None

    @staticmethod
    def _does_activity_record_have_relevant_date(
        activity_record: UserActivity,
        date_from: Optional[datetime.datetime] = None,
        date_to: Optional[datetime.datetime] = None,
    ) -> bool:
        if date_from is not None and activity_record.timestamp < date_from:
            return False

        if date_to is not None and date_to < activity_record.timestamp:
            return False

        return True
