import logging

def validate_transaction_input(amount: float, category: str, hour: int, daily_spent_so_far: float, is_vip: bool = False) -> None:
    """
    Validate inputs for transaction processing.
    
    Args:
        amount: Transaction amount
        category: Transaction category
        hour: Hour of day
        daily_spent_so_far: Total amount spent so far today
        is_vip: Whether user is VIP
        
    Raises:
        ValueError: If any input is invalid
        TypeError: If inputs are of wrong type
    """
    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be a number")
    
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    
    if amount > 10000000:  # 10 million limit
        raise ValueError("Amount exceeds maximum limit ($10,000,000)")
    
    if not isinstance(category, str):
        raise TypeError("Category must be a string")
    
    valid_categories = ['food', 'travel', 'electronics', 'other']
    if category.lower() not in valid_categories:
        raise ValueError(f"Category must be one of: {', '.join(valid_categories)}")
    
    if not isinstance(hour, int):
        raise TypeError("Hour must be an integer")
    
    if not (0 <= hour <= 23):
        raise ValueError("Hour must be between 0 and 23")
    
    if not isinstance(daily_spent_so_far, (int, float)):
        raise TypeError("Daily spent amount must be a number")
    
    if daily_spent_so_far < 0:
        raise ValueError("Daily spent amount cannot be negative")
    
    if daily_spent_so_far > 10000000:
        raise ValueError("Daily spent amount exceeds maximum limit")
    
    if not isinstance(is_vip, bool):
        raise TypeError("VIP status must be a boolean")
def validate_transaction(amount: float, category: str, hour: int, daily_spent_so_far: float, is_vip: bool = False) -> str:
    """
    Validates a financial transaction against fraud detection rules.
    
    Args:
        amount: Transaction amount
        category: Transaction category (food, travel, electronics, other)
        hour: Hour of day (0-23)
        daily_spent_so_far: Total amount spent so far today
        is_vip: Whether the user is a VIP customer (default: False)
    
    Returns:
        String in format: [STATUS] | [Reason (if not Approved)]
    """
    try:
        validate_transaction_input(amount, category, hour, daily_spent_so_far, is_vip)
    except (ValueError, TypeError) as e:
        return f"Error | {str(e)}"
    
    multiplier = 2.0 if is_vip else 1.0
    
    global_single_limit = 50000 * multiplier
    global_daily_limit = 100000 * multiplier
    
    if amount > global_single_limit:
        return f"Blocked | Single transaction exceeds ${global_single_limit:,.0f} limit"
    
    total_daily = daily_spent_so_far + amount
    if total_daily > global_daily_limit:
        return f"Blocked | Daily total (${total_daily:,.0f}) exceeds ${global_daily_limit:,.0f} limit"
    
    category_limits = {
        'food': 5000 * multiplier,
        'electronics': 30000 * multiplier
    }
    
    if category in category_limits and amount > category_limits[category]:
        return f"Blocked | {category.capitalize()} transaction exceeds ${category_limits[category]:,.0f} category limit"
    
    if (0 <= hour <= 6) or (23 <= hour <= 23):
        return f"Flagged | Transaction in high-risk window ({hour:02d}:00)"
    
    return "Approved | Transaction within all limits"


def setup_logging():
    """Setup logging configuration for fraud detection."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('fraud_detection.log'),
            logging.StreamHandler()
        ]
    )


def get_float_input(prompt: str, min_val: float = 0, max_val: float = float('inf')) -> float:
    """Get and validate float input from user."""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val:
                raise ValueError(f"Value must be at least {min_val}")
            if value > max_val:
                raise ValueError(f"Value must not exceed {max_val}")
            return value
        except ValueError as e:
            if "could not convert" in str(e):
                print("Please enter a valid number.")
            else:
                print(f"Error: {e}")
        except KeyboardInterrupt:
            raise


def get_int_input(prompt: str, min_val: int = 0, max_val: int = 23) -> int:
    """Get and validate integer input from user."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_val or value > max_val:
                raise ValueError(f"Value must be between {min_val} and {max_val}")
            return value
        except ValueError as e:
            if "could not convert" in str(e):
                print("Please enter a valid integer.")
            else:
                print(f"Error: {e}")
        except KeyboardInterrupt:
            raise


def get_category_input() -> str:
    """Get and validate category input from user."""
    valid_categories = ['food', 'travel', 'electronics', 'other']
    while True:
        try:
            category = input("Category (food/travel/electronics/other): ").lower().strip()
            if category not in valid_categories:
                raise ValueError(f"Category must be one of: {', '.join(valid_categories)}")
            return category
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            raise


def get_vip_status() -> bool:
    """Get VIP status from user."""
    while True:
        try:
            vip_input = input("Is this a VIP customer? (yes/no): ").lower().strip()
            if vip_input in ['yes', 'y']:
                return True
            elif vip_input in ['no', 'n']:
                return False
            else:
                raise ValueError("Please enter 'yes' or 'no'")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            raise


def get_transaction_details():
    """Get complete transaction details from user."""
    print("\nEnter transaction details:")
    
    try:
        amount = get_float_input("Transaction Amount ($): ", min_val=0, max_val=10000000)
        category = get_category_input()
        hour = get_int_input("Hour of day (0-23): ", min_val=0, max_val=23)
        daily_spent = get_float_input("Daily amount spent so far ($): ", min_val=0, max_val=10000000)
        is_vip = get_vip_status()
        
        return amount, category, hour, daily_spent, is_vip
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        raise


def main():
    """Main function with comprehensive exception handling."""
    setup_logging()
    logger = logging.getLogger(__name__)
    
    print("Fraud Detection Transaction Validator")
    print("=" * 50)
    
    while True:
        try:
            print("\n" + "-" * 50)
            
            try:
                amount, category, hour, daily_spent, is_vip = get_transaction_details()
            except KeyboardInterrupt:
                print("\n\nExiting Fraud Detection System...")
                break
            
            try:
                result = validate_transaction(amount, category, hour, daily_spent, is_vip)
                
                print(f"\nTransaction Result: {result}")
                
                if "Error" in result:
                    logger.error(f"Transaction validation failed: {result}")
                elif "Blocked" in result:
                    logger.warning(f"Transaction blocked: {result}")
                elif "Flagged" in result:
                    logger.info(f"Transaction flagged: {result}")
                else:
                    logger.info(f"Transaction approved: {result}")
                    
            except Exception as e:
                logger.error(f"Unexpected error during validation: {e}")
                print(f"\nUnexpected error: {e}")
                continue
            
            try:
                while True:
                    choice = input("\nValidate another transaction? (yes/no): ").lower().strip()
                    if choice in ['yes', 'no']:
                        break
                    else:
                        print("Please enter 'yes' or 'no'.")
                
                if choice == 'no':
                    print("\nThank you for using the Fraud Detection System!")
                    break
                    
            except KeyboardInterrupt:
                print("\n\nExiting Fraud Detection System...")
                break
                
        except KeyboardInterrupt:
            print("\n\nFraud Detection System interrupted. Exiting...")
            break
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}")
            print(f"\nAn unexpected error occurred: {e}")
            print("The system will continue running. Please try again.")
        finally:
            logger.info("Fraud Detection System session ended")


if __name__ == "__main__":
    main()