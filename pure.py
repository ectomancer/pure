from collections.abc import Callable
from typing import Any

π = 3.141592653589793

class ClassMethod:
    """Pure Python emulate PyClassMethod_Type() in Objects/funcobject.c,
    by python.org.
    dsfbmmg@stackoverflow.com removed functools import.
    """
    def __init__(self, func: Callable) -> None:
        self.func = func

    def __get__(self, obj: Any, cls: Callable=None) -> Callable:
        """Non-data descriptor protocol."""
        if cls is None:
            #cls = type(obj)
            cls = obj.__class__

        def newfunc(*args) -> Callable:
            """Closure."""
            return self.func(cls, *args)
        return newfunc

class StaticMethod:
    """Pure Python emulate PyStaticMethod_Type() in Objects/funcobject.c,
    by python.org.
    dsfbmmg@stackoverflow.com removed functools import.
    """
    def __init__(self, func: Callable) -> None:
        self.func = func

    def __get__(self, obj: Any, objtype: type=None) -> Callable:
        """Non-data descriptor protocol."""
        return self.func
