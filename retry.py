from functools import wraps
from typing import Callable
from typing import Any
import random


def retry(f: Callable) -> Callable:
    @wraps(f)
    def wrapper(*args: Any, **kwds: Any) -> Any:
        """
        keeps calling function until it returns not None
        """
        out = f(*args, **kwds)
        while out is None:
            out = f(*args, **kwds)
        return out
    return wrapper


@retry
def return_three() -> Any:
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
