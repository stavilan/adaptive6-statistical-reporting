#  Technical Design

## High-Level Architecture
Simple data pipeline.

The data flows like this:

I read the file line-by-line using a generator.

Each line is parsed into a clean object.

This object is passed to different "analyzers" that figure out the Country, OS, and Browser.

The results are collected, sorted, and printed.

## Main Components

models.py: Holds the data structures (like what a "Log Entry" looks like).

parser.py: Handles the logic of reading the file and using Regex to pull out the IP and User-Agent.

analyzers.py: Turning an IP into a Country and a User-Agent string into an OS/Browser.

aggregate.py: Keep track of the counts and percentages.

render.py: Responsible for the final output format (sorting and percentages).

main.py: The entry point that connects everything.

## Key Abstractions & Interfaces
 A common analyzer interface allows the counting logic to remain generic and independent of the specific dimension being analyzed.

## Extensibility
I want to make sure that if I need to change something later, I don't have to rewrite the whole thing.

New Dimensions:
If I want to track, for example, "Device Type,"
I just need to add the attribute in the relevant classes. 
I don't need to touch the aggregation logic.

New Formats: 
If I want to output a JSON file instead of printing to the console, I only need to change render.py.

## Technology Choices
Python 3.12 – Fast to develop with and well supported by the ecosystem I need.

Libraries – I chose geoip2 and ua-parser after a short review and based on the instruction.

Regex - Log files are messy. A clear, explicit regex is safer than splitting on spaces.

Caching (lru_cache) – Many requests repeat the same IPs and user agents. Caching avoids redundant parsing and improves performance.

## Trade-offs & Assumptions
Process the log file
I process the log file line by line using a generator, which allows the system to handle very large files with constant memory usage.

Error Handling
Lines that fail parsing are counted and skipped, allowing the report to be generated from the valid data instead of failing the entire run.
As a next step, failed lines could be written to a separate file (Dead-Letter Queue) for later analysis without affecting the main pipeline.

Tail Grouping
To keep the report clear and useful, only the top results are shown explicitly, while low-frequency values are grouped under “Other”.