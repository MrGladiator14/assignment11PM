import json
import logging

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def safe_json_load(filepath):
    """
    Safely read a JSON file and handle common exceptions.
    
    Args:
        filepath (str): Path to the JSON file
        
    Returns:
        dict: Parsed dictionary on success, None on failure
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data
            
    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        return None
        
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON format in {filepath}: {e}")
        return None
        
    except PermissionError:
        logger.error(f"Permission denied when accessing {filepath}")
        return None
        
    except Exception as e:
        logger.error(f"Unexpected error reading {filepath}: {e}")
        return None

if __name__ == "__main__":
    import os
    
    with open("valid.json", "w") as f:
        f.write('{"name": "test", "value": 42}')
    
    with open("invalid.json", "w") as f:
        f.write('{"name": "test", "value":}')
    
    print("Testing valid.json:")
    result = safe_json_load("valid.json")
    print(f"Result: {result}")
    
    print("\nTesting invalid.json:")
    result = safe_json_load("invalid.json")
    print(f"Result: {result}")
    
    print("\nTesting nonexistent.json:")
    result = safe_json_load("nonexistent.json")
    print(f"Result: {result}")
    
    # os.remove("valid.json")
    # os.remove("invalid.json")
