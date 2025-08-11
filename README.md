Multi-threaded Email & Number Extractor

This project is a Python-based multi-threaded tool that extracts emails and phone numbers from a given text file.
It uses:

--> threading for concurrent processing
--> re (regular expressions) for pattern matching
--> Custom thread classes for separate email & number extraction

How it works:

--> Thread 1 scans the file for emails (@ patterns).
--> Thread 2 scans the file for phone numbers (e.g., 123-456-7890).
--> Results are printed to the console.
