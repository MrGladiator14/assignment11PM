import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def process_data(data_list):
    """
    Process a list of data items, converting each to int and multiplying by 2.
    
    Args:
        data_list (list): List of items to process
        
    Returns:
        list: List of processed values (int * 2)
    """
    results = []
    
    for item in data_list:
        try:
            value = int(item)
            results.append(value * 2)
            
        except ValueError as e:
            logger.error(f"Cannot convert '{item}' to int: {e}")
            continue
            
        except TypeError as e:
            logger.error(f"Type error processing '{item}': {e}")
            continue
            
    
    return results

if __name__ == "__main__":
    test_data = ["10", "20", "invalid", None, "30", "40.5", "abc"]
    
    print("Testing fixed process_data function:")
    print(f"Input: {test_data}")
    result = process_data(test_data)
    print(f"Output: {result}")
    
    print("\nTesting edge cases:")
    print(f"Empty list: {process_data([])}")
    print(f"All valid: {process_data(['1', '2', '3'])}")
    print(f"All invalid: {process_data(['abc', 'xyz', None])}")
