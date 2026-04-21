from enum import Enum


class QuestStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"


class TimeOfDay(str, Enum):
    MORNING = "morning"
    AFTERNOON = "afternoon"
    NIGHT = "night"


class ActionType(str, Enum):
    EXPLORE = "explore"
    TALK = "talk"
    TAKE_ITEM = "take_item"
    USE_ITEM = "use_item"
    ATTACK = "attack"