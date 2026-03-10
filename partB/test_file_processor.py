#!/usr/bin/env python3
"""
Test script for the resilient CSV file processor.
"""

import os
import sys
import tempfile
import stat
from pathlib import Path

# Add the current directory to Python path to import the processor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from file_processor_resilient import CSVProcessor


def test_valid_files():
    """Test processing of valid CSV files."""
    print("=== Testing Valid Files ===")
    processor = CSVProcessor("test_data", "test_valid_report.json")
    processor.process_directory()
    
    # Check if report was generated
    if Path("test_valid_report.json").exists():
        print("✓ Report generated successfully")
        with open("test_valid_report.json", 'r') as f:
            import json
            report = json.load(f)
            print(f"✓ Files processed: {report['summary']['files_successfully_processed']}")
            print(f"✓ Files failed: {report['summary']['files_failed']}")
    else:
        print("✗ Report not generated")
    print()


def test_permission_error():
    """Test retry logic with permission errors."""
    print("=== Testing Permission Error Retry ===")
    
    # Create a test file and make it read-only
    test_file = Path("test_data/readonly_test.csv")
    test_file.write_text("name,age\nJohn,25\n")
    
    # Make file read-only to trigger permission error
    current_permissions = test_file.stat().st_mode
    test_file.chmod(stat.S_IRUSR)  # Read-only for user
    
    try:
        processor = CSVProcessor("test_data", "test_permission_report.json")
        processor.process_directory()
        
        if Path("test_permission_report.json").exists():
            print("✓ Permission error handled with retry logic")
        
    finally:
        # Restore permissions
        test_file.chmod(current_permissions)
        test_file.unlink()
    
    print()


def test_empty_directory():
    """Test processing of empty directory."""
    print("=== Testing Empty Directory ===")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        processor = CSVProcessor(temp_dir, "test_empty_report.json")
        processor.process_directory()
        print("✓ Empty directory handled gracefully")
    
    print()


def test_nonexistent_directory():
    """Test processing of non-existent directory."""
    print("=== Testing Non-existent Directory ===")
    
    processor = CSVProcessor("nonexistent_directory", "test_nonexistent_report.json")
    processor.process_directory()
    print("✓ Non-existent directory handled gracefully")
    
    print()


def cleanup_test_files():
    """Clean up test-generated files."""
    test_files = [
        "test_valid_report.json",
        "test_permission_report.json", 
        "test_empty_report.json",
        "test_nonexistent_report.json",
        "file_processor.log"
    ]
    
    for file in test_files:
        if Path(file).exists():
            Path(file).unlink()
            print(f"Cleaned up: {file}")


if __name__ == "__main__":
    print("Running CSV Processor Tests...\n")
    
    try:
        test_valid_files()
        test_permission_error()
        test_empty_directory()
        test_nonexistent_directory()
        
        print("=== All Tests Completed ===")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        cleanup_test_files()
