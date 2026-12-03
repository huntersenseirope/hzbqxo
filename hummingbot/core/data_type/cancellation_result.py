#!/usr/bin/env python
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh

from typing import NamedTuple


class CancellationResult(NamedTuple):
    order_id: str
    success: bool
