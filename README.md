# Log Analyzer

## Problem
Repeated errors are easy to miss in long log files.

## Approach
A Python script reads a log, counts errors per server, and prints an alert at 3 or more.

## How to run
    python analyzer.py

## Sample output
    === LOG REPORT ===
    db-01 had 4 errors
      ALERT: db-01 needs attention!
    web-01 had 1 errors
