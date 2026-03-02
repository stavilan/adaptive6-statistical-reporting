import os
import sys
from parser import ApacheLogParser
from analyzers import CountryAnalyzer, OSAnalyzer, BrowserAnalyzer
from aggregate import StatisticsAggregator
from render import ConsoleReportRenderer


def main():

    log_file_path = os.environ.get("LOG_FILE_PATH")
    geoip_db_path = os.environ.get("GEOIP_DB_PATH")

    if not log_file_path or not geoip_db_path:
        print("Error: Environment variables LOG_FILE_PATH and GEOIP_DB_PATH must be set.")
        sys.exit(1)

    try:
        country_analyzer = CountryAnalyzer(geoip_db_path)
    except Exception as e:
        print(f"Failed to initialize GeoIP Database: {e}")
        sys.exit(1)

    os_analyzer = OSAnalyzer()
    browser_analyzer = BrowserAnalyzer()

    analyzers = [country_analyzer, os_analyzer, browser_analyzer]
    aggregator = StatisticsAggregator(analyzers)

    log_parser = ApacheLogParser()

    try:
        for entry in log_parser.read_log_file(log_file_path):
            aggregator.process_entry(entry)
    except FileNotFoundError:
        print(f"Error: Log file not found at {log_file_path}")
        country_analyzer.close()
        sys.exit(1)

    country_analyzer.close()

    renderer = ConsoleReportRenderer()
    renderer.render(aggregator)


if __name__ == "__main__":
    main()