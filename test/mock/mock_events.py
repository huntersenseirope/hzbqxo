# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from enum import Enum
from typing import NamedTuple


class MockEventType(Enum):
    EVENT_ZERO = 0
    EVENT_ONE = 1


class MockEvent(NamedTuple):
    payload: int
