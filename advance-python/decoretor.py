# Decorator function that takes another function (`func`) and adds extra behavior around it
def decorator(func):
    # Inner (wrapper) function that defines what runs before and after `func`
    def learn():
        print("We learn Python")          # Runs before the wrapped function
        func()                           # Calls the original decorated function (`congrats`)
        print("Completed Execution")     # Runs after the wrapped function
    return learn                         # Returns the inner function without calling it yet

# Applies `@decorator` to `congrats`, replacing `congrats` with `learn`
@decorator
def congrats():
    print("Congratulations on learning python")

# Calls the decorated `congrats()` function, which runs `learn()`
congrats()