from aggregate import StatisticsAggregator


class ConsoleReportRenderer:
    def __init__(self, top_n: int = 5):
        self.top_n = top_n

    def render(self, aggregator: StatisticsAggregator) -> None:
        for dimension, stats in aggregator.statistics.items():
            print(f"{dimension}:")
            if stats.total_requests == 0:
                print("  No data\n")
                continue

            sorted_dist = sorted(
                stats.distribution.items(),
                key=lambda item: item[1],
                reverse=True
            )

            top_items = sorted_dist[:self.top_n]
            tail_items = sorted_dist[self.top_n:]

            for value, count in top_items:
                percentage = (count / stats.total_requests) * 100
                print(f"{value} {percentage:.2f}%")

            if tail_items:
                tail_count = sum(count for _, count in tail_items)
                tail_percentage = (tail_count / stats.total_requests) * 100
                print(f"Other {tail_percentage:.2f}%")

            print()

        if aggregator.failed_lines_count > 0:
            print(f"Note: {aggregator.failed_lines_count} lines failed to parse.")