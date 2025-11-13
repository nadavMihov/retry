from functools import wraps
from typing import Callable
import random


def retry(f: Callable[[], int]) -> Callable[[], int]:
    @wraps(f)
    def wrapper() -> int:
        """
        keeps calling function until it returns not None
        """
        out = f()
        while True:
            out = f()
            if out is not None:
                return out
    return wrapper


@retry
def return_three() -> int:
    """
    return 3 or None, randomly
    """
    number = random.randint(0, 5)
    if number == 3:
        return number
    return None


def main() -> None:
    print(return_three())


if __name__ == "__main__":
    main()
