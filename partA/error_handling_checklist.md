# Exception Handling Documentation

This document details the comprehensive exception handling implemented across the three programs: `decide_admission.py`, `decide_tax.py`, and `part_bonus.py`.

## Exception Handling Summary

| Program | Exceptions Caught | Recovery Actions | User Messages | Internal Logging |
|---------|------------------|------------------|---------------|------------------|
| **decide_admission.py** | `ValueError`, `TypeError`, `KeyboardInterrupt`, `Exception` | Input validation retry, graceful exit | Clear error messages with retry prompts | Session logging, error tracking |
| **decide_tax.py** | `ValueError`, `TypeError`, `KeyboardInterrupt`, `Exception` | Input validation retry, continue processing | Specific error messages, calculation status | Tax calculation logging, error tracking |
| **part_bonus.py** | `ValueError`, `TypeError`, `KeyboardInterrupt`, `Exception` | Input validation retry, transaction processing | Validation results, error explanations | Transaction logging, fraud detection alerts |

---

## Detailed Exception Handling by Program

### 1. decide_admission.py

#### Exceptions Caught:
- **`ValueError`**: Invalid numeric ranges for scores, invalid category/recommendation values
- **`TypeError`**: Wrong data types for inputs
- **`KeyboardInterrupt`**: User cancellation (Ctrl+C)
- **`Exception`**: Catch-all for unexpected errors

#### Recovery Actions:
- **Input Validation**: Retry prompts for invalid inputs
- **Graceful Exit**: Clean shutdown on user cancellation
- **Continue Processing**: System continues running after unexpected errors
- **Session Logging**: Always logs session end in `finally` block

#### User Sees:
```
Error: Entrance score must be between 0 and 100
Please try again.

Enter student details:
Entrance Score (0-100): 
```

#### Internal Logging:
```
2024-03-10 12:53:15,123 - INFO - Admission decision processed: ADMITTED (Scholarship) for entrance_score=95.0, gpa=8.5
2024-03-10 12:53:20,456 - ERROR - Unexpected error in main: division by zero
2024-03-10 12:53:25,789 - INFO - Admission Decision System session ended
```

---

### 2. decide_tax.py

#### Exceptions Caught:
- **`ValueError`**: Negative income, income exceeding limits
- **`TypeError`**: Non-numeric income input
- **`KeyboardInterrupt`**: User cancellation
- **`Exception`**: Unexpected calculation errors

#### Recovery Actions:
- **Input Validation**: Retry prompts with specific error guidance
- **Continue Loop**: System continues processing after errors
- **Clean Exit**: Graceful shutdown on user request
- **Success Logging**: Logs successful calculations

#### User Sees:
```
Error: Income cannot be negative
Please enter a valid number.

Annual Income (₹): 
```

#### Internal Logging:
```
2024-03-10 12:53:15,123 - INFO - Tax calculated successfully for income: ₹500,000.00
2024-03-10 12:53:20,456 - ERROR - Input validation error: Income exceeds maximum limit (₹100 crore)
2024-03-10 12:53:25,789 - INFO - Tax calculator session ended
```

---

### 3. part_bonus.py

#### Exceptions Caught:
- **`ValueError`**: Invalid amounts, categories, time ranges
- **`TypeError`**: Wrong data types for all inputs
- **`KeyboardInterrupt`**: User cancellation at any point
- **`Exception`**: Unexpected validation errors

#### Recovery Actions:
- **Input Validation**: Separate validation functions with retry logic
- **Transaction Processing**: Continue processing subsequent transactions
- **Fraud Detection Logging**: Different log levels based on transaction status
- **Session Management**: Complete session tracking

#### User Sees:
```
Error: Category must be one of: food, travel, electronics, other
Category (food/travel/electronics/other): 
```

#### Internal Logging:
```
2024-03-10 12:53:15,123 - INFO - Transaction approved: Approved | Transaction within all limits
2024-03-10 12:53:20,456 - WARNING - Transaction blocked: Blocked | Single transaction exceeds $100,000 limit
2024-03-10 12:53:25,789 - ERROR - Transaction validation failed: Error | Amount exceeds maximum limit ($10,000,000)
```

---

## Example Transformations

### BEFORE Exception Handling
```python
# Original decide_admission.py
entrance_score = 72
gpa = 8.5
has_recommendation = 'yes'
category = 'general'
extracurricular_score = 9

decision, reason, bonus_details, effective_score = decide_admission(
    entrance_score, gpa, has_recommendation, category, extracurricular_score
)
print(f"Result:\n{decision}")
```

### AFTER Exception Handling
```python
# Enhanced decide_admission.py
def get_user_input():
    """Get user input with validation."""
    while True:
        try:
            print("\nEnter student details:")
            
            entrance_score = float(input("Entrance Score (0-100): "))
            gpa = float(input("GPA (0-10): "))
            has_recommendation = input("Has recommendation? (yes/no): ").lower().strip()
            category = input("Category (general/obc/sc_st): ").lower().strip()
            extracurricular_score = float(input("Extracurricular Score (0-10): "))
            
            # Validate inputs before returning
            validate_inputs(entrance_score, gpa, has_recommendation, category, extracurricular_score)
            
            return entrance_score, gpa, has_recommendation, category, extracurricular_score
            
        except ValueError as e:
            print(f"\nError: {e}")
            print("Please try again.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            raise
        except Exception as e:
            print(f"\nUnexpected error: {e}")
            print("Please try again.")

def main():
    setup_logging()
    logger = logging.getLogger(__name__)
    
    print("Student Admission Decision System")
    print("=" * 40)
    
    while True:
        try:
            entrance_score, gpa, has_recommendation, category, extracurricular_score = get_user_input()
            
            decision, reason, bonus_details, effective_score = decide_admission(
                entrance_score, gpa, has_recommendation, category, extracurricular_score
            )
            
            print(f"\nResult:\n{decision}")
            print(f"Reason: {reason}")
            
            logger.info(f"Admission decision processed: {decision} for entrance_score={entrance_score}, gpa={gpa}")
            
        except KeyboardInterrupt:
            print("\n\nExiting Admission Decision System...")
            break
        except Exception as e:
            logger.error(f"Unexpected error in main: {e}")
            print(f"\nAn unexpected error occurred: {e}")
            print("The system will continue running. Please try again.")
    finally:
        logger.info("Admission Decision System session ended")
```

---

### BEFORE Exception Handling (Tax Calculator)
```python
# Original decide_tax.py
while True:
    try:
        income_input = input("\nAnnual Income (₹): ").strip()
        if income_input.lower() in ['quit', 'exit', 'q']:
            print("Exiting calculator...")
            break
        
        annual_income = float(income_input)
        
        if annual_income < 0:
            print("Income cannot be negative. Please try again.")
            continue
        
        tax_details = calculator.calculate_tax(annual_income)
        calculator.display_tax_breakdown(tax_details)
        
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except KeyboardInterrupt:
        print("\nExiting calculator...")
        break
```

### AFTER Exception Handling (Tax Calculator)
```python
# Enhanced decide_tax.py
def main():
    """Main function to run the tax calculator with comprehensive error handling."""
    setup_logging()
    logger = logging.getLogger(__name__)
    calculator = TaxCalculator()
    
    print("Indian Income Tax Calculator (New Regime FY 2024-25)")
    print("Enter your annual income in rupees (or 'quit' to exit):")
    
    while True:
        try:
            # Get user input
            annual_income = get_valid_income()
            
            if annual_income is None:
                print("Exiting calculator...")
                break
            
            # Calculate tax with error handling
            try:
                tax_details = calculator.calculate_tax(annual_income)
                calculator.display_tax_breakdown(tax_details)
                
                # Log successful calculation
                logger.info(f"Tax calculated successfully for income: ₹{annual_income:,.2f}")
                
            except (ValueError, TypeError) as e:
                logger.error(f"Input validation error: {e}")
                print(f"\nError: {e}")
                print("Please check your input and try again.")
                continue
            
            except Exception as e:
                logger.error(f"Unexpected calculation error: {e}")
                print(f"\nAn error occurred during calculation: {e}")
                print("Please try again or contact support if the issue persists.")
                continue
            
            else:
                # This runs only if no exceptions occurred in the try block
                print("\nCalculation completed successfully!")
                
            finally:
                # This always runs, regardless of exceptions
                print("-" * 60)
                
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted by user. Exiting...")
            logger.info("Calculator session ended by user (KeyboardInterrupt)")
            break
            
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}")
            print(f"\nAn unexpected error occurred: {e}")
            print("The calculator will continue running. Please try again.")
            
    logger.info("Tax calculator session ended")
```

---

## Key Improvements Made

1. **Specific Exception Handling**: No bare `except:` clauses - all catch specific exception types
2. **Input Validation**: Comprehensive validation with `raise` statements and meaningful error messages
3. **User Experience**: Clear, user-friendly error messages with retry prompts
4. **Logging**: Detailed internal logging with different levels (INFO, WARNING, ERROR)
5. **Graceful Degradation**: Systems continue running after unexpected errors
6. **Full Exception Structure**: Proper use of `try/except/else/finally` blocks
7. **Session Management**: Complete session tracking from start to end
8. **Error Recovery**: Intelligent recovery actions based on error type

## Files Generated

- `admission_errors.log` - Admission system logging
- `tax_calculator.log` - Tax calculator logging  
- `fraud_detection.log` - Transaction validation logging

All programs now provide robust error handling while maintaining excellent user experience and comprehensive internal logging.
