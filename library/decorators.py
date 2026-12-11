def log_action(func):

    def wrapper(*args, **kwargs):
        print(f"\nExecuting: {func.__name__}")

        try:
            result = func(*args, **kwargs)
            print("Operation completed successfully.")
            return result

        except Exception as error:
            print("Error:", error)
            raise

    return wrapper