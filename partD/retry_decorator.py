import time
import functools
from typing import Callable, Any, Type, Tuple, Optional

def retry(max_attempts: int = 3, delay: int = 1, 
          exceptions: Tuple[Type[Exception], ...] = Exception,
          backoff_factor: int = 2) -> Callable:
    """
    Decorator that retries a function upon exception with exponential backoff.
    
    Args:
        max_attempts: Maximum number of retry attempts (default: 3)
        delay: Initial delay in seconds (default: 1)
        exceptions: Tuple of exception types to catch (default: all exceptions)
        backoff_factor: Multiplier for exponential backoff (default: 2)
    
    Returns:
        Decorated function that will retry on failure
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_attempt = 0
            current_delay = delay
            
            while current_attempt < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    current_attempt += 1
                    
                    if current_attempt >= max_attempts:
                        print(f"Function {func.__name__} failed after {max_attempts} attempts. "
                              f"Final error: {type(e).__name__}: {e}")
                        raise
                    
                    print(f"Attempt {current_attempt} failed for {func.__name__}. "
                          f"Error: {type(e).__name__}: {e}. "
                          f"Retrying in {current_delay} seconds...")
                    
                    time.sleep(current_delay)
                    current_delay *= backoff_factor
            
            return None  # This line should never be reached
        
        return wrapper
    return decorator


# Usage example
if __name__ == "__main__":
    @retry(max_attempts=3, delay=1)
    def unreliable_function():
        """Example function that fails a few times before succeeding."""
        import random
        if random.random() < 0.7:  # 70% chance of failure
            raise ValueError("Random failure occurred!")
        return "Success!"
    
    @retry(max_attempts=4, delay=0.5, exceptions=(ValueError, TypeError))
    def specific_exception_function():
        """Example function that only retries on specific exceptions."""
        import random
        rand_num = random.random()
        if rand_num < 0.5:
            raise ValueError("Value error occurred!")
        elif rand_num < 0.8:
            raise TypeError("Type error occurred!")
        else:
            raise RuntimeError("Runtime error - won't be retried!")
    
    print("Testing unreliable function:")
    try:
        result = unreliable_function()
        print(f"Result: {result}")
    except Exception as e:
        print(f"Final failure: {e}")
    
    print("\nTesting specific exception function:")
    try:
        result = specific_exception_function()
        print(f"Result: {result}")
    except Exception as e:
        print(f"Final failure: {e}")
