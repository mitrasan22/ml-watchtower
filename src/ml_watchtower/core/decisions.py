from enum import Enum


class Decision(str, Enum):
    IGNORE = "ignore"
    MONITOR = "monitor"
    INVESTIGATE = "investigate"
    ACT = "act"


class Action(str, Enum):
    NO_OP = "no_op"
    ALERT = "alert"
    ROLLBACK = "rollback"
    RETRAIN = "retrain"
    ADJUST_POLICY = "adjust_policy"
    THROTTLE = "throttle"
