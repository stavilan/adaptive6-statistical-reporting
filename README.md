# Apache Log Statistical Reporter

A Python-based tool that processes Apache server logs to generate statistical reports on **Country**, **OS**, and **Browser** distribution.

## Prerequisites

- Python 3.12+
- GeoLite2 Country database (`.mmdb` file) — download for free from [MaxMind](https://dev.maxmind.com/geoip/geolite2-free-geolocation-data)

## Installation
```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Configuration

Set the following environment variables before running:
```bash
# Linux / macOS
export LOG_FILE_PATH="path/to/apache_log.txt"
export GEOIP_DB_PATH="path/to/GeoLite2-Country.mmdb"

# Windows (PowerShell)
$env:LOG_FILE_PATH="path/to/apache_log.txt"
$env:GEOIP_DB_PATH="path/to/GeoLite2-Country.mmdb"
```

## Usage
```bash
python main.py
```

## Sample Output
```
Country:
United States  35.10%
United Kingdom 27.55%
Ukraine        20.33%
China          10.34%
Bolivia         4.38%
Other           2.30%

OS:
Windows        64.36%
Mac OS         22.15%
Linux          12.38%
Unknown         1.11%

Browser:
Chrome         35.45%
Safari         29.28%
Edge           23.17%
Unknown        12.10%
```
