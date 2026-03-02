import re
from typing import Iterator
from models import LogEntry


class ApacheLogParser:

    LOG_PATTERN = re.compile(r"""
            ^(?P<ip>\S+)           
            \s\S+\s\S+\s           
            \[.*?\]\s              
            ".*?"\s                
            \d+\s                  
            (?:\d+|-)\s           
            ".*?"\s                
            "(?P<user_agent>.*?)"  
        """, re.VERBOSE)


    def parse_line(self, line: str) -> LogEntry | None:

        match = self.LOG_PATTERN.match(line)
        if not match:
            return None

        return LogEntry(
            ip_address=match.group("ip"),
            user_agent=match.group("user_agent")
        )

    def read_log_file(self, file_path: str) -> Iterator[LogEntry | None]:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                yield self.parse_line(line)