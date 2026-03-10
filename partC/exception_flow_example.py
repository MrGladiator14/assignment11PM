import json

def demonstrate_exception_flow():
    try:
        print("1. TRY block: Starting execution")
        data = '{"name": "Alice", "age": 25}'
        parsed = json.loads(data)
        print(f"2. TRY block: Successfully parsed {parsed}")
        
    except json.JSONDecodeError as e:
        print(f"3. EXCEPT block: JSON decode error - {e}")
        
    else:
        print("4. ELSE block: No exceptions occurred, processing valid data")
        print(f"   Name: {parsed['name']}, Age: {parsed['age']}")
        
    finally:
        print("5. FINALLY block: Cleanup operations (always executes)")

# Test with valid JSON
print("=== Test with valid JSON ===")
demonstrate_exception_flow()

print("\n=== Test with invalid JSON ===")
def demonstrate_with_error():
    try:
        print("1. TRY block: Starting execution")
        data = '{"name": "Bob", "age":}'
        parsed = json.loads(data)
        print(f"2. TRY block: Successfully parsed {parsed}")
        
    except json.JSONDecodeError as e:
        print(f"3. EXCEPT block: JSON decode error - {e}")
        
    else:
        print("4. ELSE block: No exceptions occurred, processing valid data")
        
    finally:
        print("5. FINALLY block: Cleanup operations (always executes)")

demonstrate_with_error()

print("\n=== What happens if exception occurs in ELSE block ===")
def demonstrate_else_exception():
    try:
        print("1. TRY block: Starting execution")
        data = '{"name": "Charlie"}'
        parsed = json.loads(data)
        print(f"2. TRY block: Successfully parsed {parsed}")
        
    except json.JSONDecodeError as e:
        print(f"3. EXCEPT block: JSON decode error - {e}")
        
    else:
        print("4. ELSE block: No exceptions occurred, processing valid data")
        # This will cause a KeyError
        age = parsed['age']  # Key doesn't exist
        print(f"   Age: {age}")
        
    finally:
        print("5. FINALLY block: Cleanup operations (always executes)")

demonstrate_else_exception()
