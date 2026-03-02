from dataclasses import dataclass, field
from typing import Dict

@dataclass(frozen=True)
class LogEntry:
    ip_address: str
    user_agent: str

@dataclass
class DimensionStatistics:
    dimension_name: str
    total_requests: int = 0
    distribution: Dict[str, int] = field(default_factory=dict)

    def add_occurrence(self, value: str) -> None:
        self.distribution[value] = self.distribution.get(value, 0) + 1
        self.total_requests += 1