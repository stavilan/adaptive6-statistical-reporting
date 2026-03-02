from typing import List
from models import DimensionStatistics, LogEntry
from analyzers import DimensionAnalyzer


class StatisticsAggregator:

    def __init__(self, analyzers: List[DimensionAnalyzer]):
        self.analyzers = analyzers
        self.failed_lines_count = 0


        self.statistics = {
            analyzer.dimension_name: DimensionStatistics(analyzer.dimension_name)
            for analyzer in analyzers
        }

    def process_entry(self, entry: LogEntry | None) -> None:

        if entry is None:
            self.failed_lines_count += 1
            return

        for analyzer in self.analyzers:
            value = analyzer.extract(entry)
            self.statistics[analyzer.dimension_name].add_occurrence(value)