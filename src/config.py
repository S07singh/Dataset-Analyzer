from dataclasses import dataclass, field
from typing import Literal


@dataclass
class CleaningConfig:
    missing_strategy_numeric: Literal["mean", "median"] = "mean"
    missing_strategy_categorical: Literal["mode", "constant"] = "mode"
    constant_fill_value: str = "Unknown"


@dataclass
class OutlierConfig:
    method: Literal["zscore", "iqr"] = "zscore"
    zscore_threshold: float = 3.0
    iqr_multiplier: float = 1.5


@dataclass
class AppConfig:
    cleaning: CleaningConfig = field(default_factory=CleaningConfig)
    outliers: OutlierConfig = field(default_factory=OutlierConfig)
