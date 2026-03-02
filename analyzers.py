import functools
from typing import Protocol
import geoip2.database
from geoip2.errors import AddressNotFoundError
from ua_parser import user_agent_parser
from models import LogEntry

UNKNOWN = "Unknown"

class DimensionAnalyzer(Protocol):
    @property
    def dimension_name(self) -> str:
        ...

    def extract(self, entry: LogEntry) -> str:
        ...


class CountryAnalyzer:
    def __init__(self, db_path: str):
        self._dimension_name = "Country"
        self.reader = geoip2.database.Reader(db_path)

    @property
    def dimension_name(self) -> str:
        return self._dimension_name

    def extract(self, entry: LogEntry) -> str:
        try:
            response = self.reader.country(entry.ip_address)
            return response.country.name or UNKNOWN
        except (AddressNotFoundError, ValueError):
            return UNKNOWN

    def close(self):
        self.reader.close()


class OSAnalyzer:
    def __init__(self):
        self._dimension_name = "OS"

    @property
    def dimension_name(self) -> str:
        return self._dimension_name

    @functools.lru_cache(maxsize=1024)
    def extract(self, entry: LogEntry) -> str:
        parsed = user_agent_parser.ParseOS(entry.user_agent)
        return parsed.get('family', UNKNOWN)


class BrowserAnalyzer:
    def __init__(self):
        self._dimension_name = "Browser"

    @property
    def dimension_name(self) -> str:
        return self._dimension_name

    @functools.lru_cache(maxsize=1024)
    def extract(self, entry: LogEntry) -> str:
        parsed = user_agent_parser.ParseUserAgent(entry.user_agent)
        return parsed.get('family', UNKNOWN)