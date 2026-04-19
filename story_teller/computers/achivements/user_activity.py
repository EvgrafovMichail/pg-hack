from collections.abc import Sequence
from enum import StrEnum
from typing import Final

from story_teller.computers.common import count_records_with_same_key
from story_teller.computers.utils import register
from story_teller.data_models.core import (
    ComputitionResult,
    ComputitionResultValue,
)
from story_teller.data_models.user_activity import UserActivity
from story_teller.enumerations import (
    AchivementID,
    ContentType,
    ResultType,
)
from story_teller.story_teller import Computer


LABEL_PERCENT: Final[str] = "percent"

ACHIVEMENT_NAME_TO_COMPUTER = dict[AchivementID, Computer[Sequence[UserActivity]]]()


class _WeekPeriodActivityBasedAchivementComputer:
    ACTIVITY_THRESHOLD: Final[float] = 0.8

    class WeekDayType(StrEnum):
        WORK = "work"
        HOLIDAY = "holiday"

    @classmethod
    def compute_achivement_result(
        cls,
        data: Sequence[UserActivity],
        week_day_type: WeekDayType,
        achivement_id: AchivementID,
        description_template: str,
        threshold: float = ACTIVITY_THRESHOLD,
    ) -> ComputitionResult:
        result = ComputitionResult(
            id=achivement_id.value,
            result_type=ResultType.ACHIVEMENT,
            content_type=ContentType.TEXT,
            values=[],
            description_template="",
        )

        if not data:
            return result

        values = cls._get_achivement_computition_values(
            data=data,
            week_day_type=week_day_type,
            threshold=threshold,
        )

        return ComputitionResult(
            id=achivement_id.value,
            result_type=ResultType.ACHIVEMENT,
            content_type=ContentType.TEXT,
            values=values,
            description_template=description_template if values else "",
        )

    @classmethod
    def _get_achivement_computition_values(
        cls,
        data: Sequence[UserActivity],
        week_day_type: WeekDayType,
        threshold: float,
    ) -> list[ComputitionResultValue]:
        actions_percent = cls._get_actions_percent_for_given_week_day_type(
            data=data,
            week_day_type=week_day_type,
        )

        if actions_percent < threshold:
            return []

        value = ComputitionResultValue(
            label=LABEL_PERCENT,
            value=round(actions_percent, 2) * 100,
        )
        return [value]

    @classmethod
    def _get_actions_percent_for_given_week_day_type(
        cls,
        data: Sequence[UserActivity],
        week_day_type: WeekDayType,
    ) -> float:
        week_day_type_to_actions_amount = count_records_with_same_key(
            items=data,
            get_key=cls._get_week_day_type_from_user_activity_data,
        )
        actions_amount = week_day_type_to_actions_amount.get(week_day_type, 0)

        return actions_amount / len(data)

    @classmethod
    def _get_week_day_type_from_user_activity_data(
        cls, user_activity: UserActivity
    ) -> WeekDayType:
        week_day_id = user_activity.timestamp.weekday()

        if week_day_id < 5:
            return cls.WeekDayType.WORK

        return cls.WeekDayType.HOLIDAY


@register(name=AchivementID.ON_SCHEDULE, registry=ACHIVEMENT_NAME_TO_COMPUTER)
class OnScheduleAchivementComputer(_WeekPeriodActivityBasedAchivementComputer):
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Многие могут позавидовать твоей дисциплине и work-life balance!\n"
        f"%({LABEL_PERCENT})s%% твоей деятельности приходится на рабочую неделю!\n"
        "Идеальный баланс между работой и отдыхом - хороший фундамент для "
        "будущих достижений!"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_achivement_result(
            data=data,
            week_day_type=cls.WeekDayType.WORK,
            achivement_id=AchivementID.ON_SCHEDULE,
            description_template=cls.DESCRIPTION_TEMPLATE,
        )


@register(name=AchivementID.WEEKEND_WORKER, registry=ACHIVEMENT_NAME_TO_COMPUTER)
class WeekendWorkerAchivementComputer(_WeekPeriodActivityBasedAchivementComputer):
    DESCRIPTION_TEMPLATE: Final[str] = (
        "Отдых тебе только сниться, ведь ты отдаешься учебе даже на выходных!\n"
        f"%({LABEL_PERCENT})s%% твоей деятельности приходится на выходные!\n"
    )

    @classmethod
    def compute(cls, data: Sequence[UserActivity]) -> ComputitionResult:
        return cls.compute_achivement_result(
            data=data,
            week_day_type=cls.WeekDayType.HOLIDAY,
            achivement_id=AchivementID.WEEKEND_WORKER,
            description_template=cls.DESCRIPTION_TEMPLATE,
        )
