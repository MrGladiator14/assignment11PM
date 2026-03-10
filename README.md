# Assignment 11PM - Week 3

A comprehensive Python assignment covering exception handling, file processing, and practical applications.

## Project Structure

- **partA/** - Decision making systems with robust error handling
  - `decide_admission.py` - Student admission decision system
  - `decide_tax.py` - Indian income tax calculator (New Regime FY 2024-25)
  - `part_bonus.py` - Additional bonus exercises
  - `error_handling_checklist.md` - Error handling best practices

- **partB/** - Resilient file processing
  - `file_processor_resilient.py` - CSV file processor with retry logic and comprehensive error handling

- **partC/** - Exception flow examples
  - `exception_flow_example.py` - Demonstrations of exception handling patterns

- **partD/** - Programming challenges
  - `prompt.txt` - Python decorator challenge with retry functionality

## Key Features

- Comprehensive error handling and logging
- Input validation with user-friendly error messages
- Retry mechanisms for transient failures
- Detailed reporting and audit trails
- Practical real-world applications

## Running the Code

Each module can be run independently:

```bash
# Admission decision system
python partA/decide_admission.py

# Tax calculator
python partA/decide_tax.py

# CSV file processor
python partB/file_processor_resilient.py <input_directory>
```

## Dependencies

- Python 3.6+
- Standard library modules only (csv, json, logging, pathlib, etc.)
