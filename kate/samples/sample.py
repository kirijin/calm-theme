#!/usr/bin/env python3
"""CalmNight demo module.

A docstring: Documentation role.  @param x - CommentVar token.
"""
from __future__ import annotations  # Import role

import os as _os                    # Import role

class WeatherService:               # DataType role
    """Fetch forecast data."""

    RATE_LIMIT = 120                # Constant role

    def __init__(self, city: str, ttl: int = 60) -> None:  # Function, DataType, DecVal
        self.city = city            # Variable role
        self._ttl = ttl

    @property                       # Annotation role
    def key(self) -> str:
        return f"{self.city}:{self._ttl}"   # SpecialString role

    def notify(self, count: int) -> bool:   # Function, DataType (bool)
        if count > self.RATE_LIMIT:         # ControlFlow, Operator
            raise ValueError("rate exceeded")   # Keyword(raise), Function, String
        return True                 # Keyword(return), Constant(True)

# trailing comment - Comment role
BASE = 0xFF + 3.5e2                 # BaseN, Float, Operator