"""
Explore custom decorators in python
"""

import datetime


def analyze(func):
    """
    Custom decorator
    """

    def inner(*args):
        start = datetime.datetime.now()

        result = func(args)

        end = datetime.datetime.now()
        total = end - start
        print(f"function {func.__name__} took {total} to complete")

        return result
    return inner


@analyze
def double(x):
    return x*2

def main():
    double(3)

if __name__ == "__main__":
    main()
