from enum import StrEnum


class ContentType(StrEnum):
    TEXT = "text"
    VISUAL = "visual"


class ResultType(StrEnum):
    ACHIVEMENT = "achivement"
    METRIC = "metric"


class MetricID(StrEnum):
    ACTIONS_DONE = "actions_done"
    ACTION_TYPE_STAT = "action_type_stat"
    ACTION_MOST_POPULAR = "action_most_popular"
    COURSE_ACTIVITY_STAT = "course_activity"
    COURSE_MOST_ACTIVE = "course_most_active"
    DATE_ACTIVITY_STAT = "date_activity_stat"
    DATE_MOST_ACTIVE = "date_most_active"


class AchivementID(StrEnum):
    ON_SCHEDULE = "on_schedule"
    WEEKEND_WORKER = "weekend_worker"
