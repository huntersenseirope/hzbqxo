# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import time
from typing import Optional

from hummingbot.core.api_throttler.async_throttler import AsyncThrottler


async def get_current_server_time(
    throttler: Optional[AsyncThrottler] = None,
    domain: str = "",
) -> float:
    return time.time()
