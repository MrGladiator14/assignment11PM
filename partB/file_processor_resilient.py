#!/usr/bin/env python3
"""
Resilient CSV File Processor

Handles processing of CSV files with comprehensive error handling,
retry logic for permission errors, and detailed reporting.
"""

import csv
import json
import time
import traceback
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import logging


class CSVProcessor:
    def __init__(self, input_directory: str, output_file: str = "processing_report.json"):
        self.input_directory = Path(input_directory)
        self.output_file = output_file
        self.processing_report = {
            "files_processed": [],
            "files_failed": [],
            "error_details": {}
        }
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('file_processor.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def read_csv_file(self, file_path: Path, max_retries: int = 3) -> Tuple[Optional[List[Dict]], Optional[str]]:
        """
        Read a CSV file with retry logic for permission errors.
        
        Args:
            file_path: Path to the CSV file
            max_retries: Maximum number of retries for permission errors
            
        Returns:
            Tuple of (data, error_message)
        """
        for attempt in range(max_retries + 1):
            try:
                if file_path.stat().st_size == 0:
                    return None, f"File is empty: {file_path.name}"
                
                with open(file_path, 'r', newline='', encoding='utf-8') as csvfile:
                    first_line = csvfile.readline()
                    if not first_line.strip():
                        return None, f"File appears to be empty: {file_path.name}"
                    
                    csvfile.seek(0)
                    
                    reader = csv.DictReader(csvfile)
                    data = list(reader)
                    
                    if not data:
                        return None, f"No data rows found in CSV: {file_path.name}"
                    
                    return data, None
                    
            except PermissionError as e:
                if attempt < max_retries:
                    self.logger.warning(f"Permission error on {file_path.name}, retry {attempt + 1}/{max_retries}: {e}")
                    time.sleep(1)  # Wait 1 second between retries
                    continue
                else:
                    error_msg = f"Permission error after {max_retries} retries: {e}"
                    self.logger.error(f"Failed to access {file_path.name}: {error_msg}")
                    return None, error_msg
                    
            except csv.Error as e:
                error_msg = f"CSV parsing error: {e}"
                self.logger.error(f"Failed to parse {file_path.name}: {error_msg}")
                return None, error_msg
                
            except UnicodeDecodeError as e:
                error_msg = f"File encoding error: {e}"
                self.logger.error(f"Failed to decode {file_path.name}: {error_msg}")
                return None, error_msg
                
            except Exception as e:
                error_msg = f"Unexpected error: {e}"
                self.logger.error(f"Unexpected error reading {file_path.name}: {error_msg}")
                return None, error_msg
        
        return None, "Unknown error occurred"
    
    def calculate_aggregates(self, data: List[Dict]) -> Dict[str, Any]:
        """
        Calculate basic aggregates for the CSV data.
        
        Args:
            data: List of dictionaries representing CSV rows
            
        Returns:
            Dictionary containing aggregate statistics
        """
        if not data:
            return {}
        
        aggregates = {
            "total_rows": len(data),
            "total_columns": len(data[0]),
            "column_names": list(data[0].keys()),
            "numeric_columns": {},
            "non_numeric_columns": []
        }
        
        for column in aggregates["column_names"]:
            numeric_values = []
            
            for row in data:
                value = row.get(column, "").strip()
                if value:
                    try:
                        numeric_values.append(float(value))
                    except ValueError:
                        pass
            
            if numeric_values:
                aggregates["numeric_columns"][column] = {
                    "count": len(numeric_values),
                    "sum": sum(numeric_values),
                    "mean": sum(numeric_values) / len(numeric_values),
                    "min": min(numeric_values),
                    "max": max(numeric_values)
                }
            else:
                aggregates["non_numeric_columns"].append(column)
        
        return aggregates
    
    def _add_failed_file(self, filename: str, error_msg: str, traceback_str: str) -> None:
        """Helper method to add failed file to report."""
        self.processing_report["files_failed"].append(filename)
        self.processing_report["error_details"][filename] = {
            "error": error_msg,
            "traceback": traceback_str
        }
    
    def process_single_file(self, file_path: Path) -> bool:
        """
        Process a single CSV file.
        
        Args:
            file_path: Path to the CSV file
            
        Returns:
            True if processing succeeded, False otherwise
        """
        try:
            self.logger.info(f"Processing file: {file_path.name}")
            
            data, error_msg = self.read_csv_file(file_path)
            
            if error_msg:
                full_traceback = traceback.format_exc()
                self._add_failed_file(file_path.name, error_msg, full_traceback)
                self.logger.error(f"Failed to process {file_path.name}: {error_msg}")
                return False
            
            aggregates = self.calculate_aggregates(data)
            
            self.processing_report["files_processed"].append({
                "filename": file_path.name,
                "aggregates": aggregates
            })
            
            self.logger.info(f"Successfully processed {file_path.name}")
            return True
            
        except Exception as e:
            error_msg = f"Unexpected processing error: {e}"
            full_traceback = traceback.format_exc()
            
            self._add_failed_file(file_path.name, error_msg, full_traceback)
            self.logger.error(f"Unexpected error processing {file_path.name}: {error_msg}")
            self.logger.error(f"Full traceback:\n{full_traceback}")
            return False
    
    def process_directory(self) -> None:
        """
        Process all CSV files in the input directory.
        """
        if not self.input_directory.exists():
            self.logger.error(f"Input directory does not exist: {self.input_directory}")
            return
        
        if not self.input_directory.is_dir():
            self.logger.error(f"Input path is not a directory: {self.input_directory}")
            return
        
        csv_files = list(self.input_directory.glob("*.csv"))
        
        if not csv_files:
            self.logger.warning(f"No CSV files found in directory: {self.input_directory}")
            return
        
        self.logger.info(f"Found {len(csv_files)} CSV files to process")
        
        for file_path in csv_files:
            self.process_single_file(file_path)
        
        self.generate_report()
    
    def generate_report(self) -> None:
        """
        Generate and save the processing report.
        """
        self.processing_report["summary"] = {
            "total_files_found": len(self.processing_report["files_processed"]) + len(self.processing_report["files_failed"]),
            "files_successfully_processed": len(self.processing_report["files_processed"]),
            "files_failed": len(self.processing_report["files_failed"]),
            "success_rate": (
                len(self.processing_report["files_processed"]) / 
                (len(self.processing_report["files_processed"]) + len(self.processing_report["files_failed"]))
                * 100 if (len(self.processing_report["files_processed"]) + len(self.processing_report["files_failed"])) > 0 else 0
            )
        }
        
        try:
            with open(self.output_file, 'w', encoding='utf-8') as f:
                json.dump(self.processing_report, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"Processing report saved to: {self.output_file}")
            self.logger.info(f"Summary: {self.processing_report['summary']['files_successfully_processed']} successful, "
                           f"{self.processing_report['summary']['files_failed']} failed "
                           f"({self.processing_report['summary']['success_rate']:.1f}% success rate)")
            
        except Exception as e:
            self.logger.error(f"Failed to save report: {e}")


def main():
    """
    Main function to run the CSV processor.
    """
    import argparse
    
    parser = argparse.ArgumentParser(description="Resilient CSV File Processor")
    parser.add_argument("input_directory", help="Directory containing CSV files to process")
    parser.add_argument("-o", "--output", default="processing_report.json", 
                       help="Output report file (default: processing_report.json)")
    
    args = parser.parse_args()
    
    processor = CSVProcessor(args.input_directory, args.output)
    processor.process_directory()


if __name__ == "__main__":
    main()
