from enum import StrEnum


class MetricName(StrEnum):
    ACTIONS_GENERAL = "actions_general"
    COURSE_WITH_MOST_ACTIONS = "course_with_most_actions"
    MOST_POPULAR_ACTION = "most_popular_action"
    MOST_ACTIVE_DAY = "most_active_day"
    COURSE_STAT = "course_stat"
    ACTION_STAT = "action_stat"
    DATE_STAT = "date_stat"
