"""Enumerations for business domains and configurations."""

from enum import Enum


class Industry(str, Enum):
    TECHNOLOGY = "tech"
    HEALTHCARE = "healthcare"
    FINANCE = "finance"
    EDUCATION = "education"
    ECOMMERCE = "ecommerce"
    MANUFACTURING = "manufacturing"
    OTHER = "other"


class Stage(str, Enum):
    EARLY = "early"
    GROWTH = "growth"
    MATURE = "mature"


class Region(str, Enum):
    NORTH_AMERICA = "na"
    EUROPE = "eu"
    ASIA_PACIFIC = "apac"
    LATAM = "latam"
    MIDDLE_EAST = "me"
    AFRICA = "africa"
    GLOBAL = "global"


class AnalysisType(str, Enum):
    FULL = "full"
    MARKET = "market"
    FINANCIAL = "financial"
    STRATEGY = "strategy"
    RISK = "risk"
