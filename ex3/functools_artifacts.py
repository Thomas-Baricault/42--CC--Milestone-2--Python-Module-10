#!/usr/bin/python3

from operator import add, mul
from functools import lru_cache, partial, reduce, singledispatch
from typing import Any, Callable, Dict, List


def spell_reducer(spells: List[int], operation: str) -> int:
    """Reduce spell powers

    Parameters
    ----------
    spells : List[int]
        The powers to combine
    operation : str
        The operation to do

    Returns
    -------
    int
        The final reduced value

    Raises
    ------
    ValueError
        If the operation is neither 'add', 'multiply', 'max' or 'min'
    """

    if operation == "add":
        func = add
    elif operation == "multiply":
        func = mul
    elif operation == "max":
        func = max
    elif operation == "min":
        func = min
    else:
        raise ValueError(f"Operation '{operation}' is not supported")
    return reduce(func, spells)


def partial_enchanter(base_enchantment: Callable) -> Dict[str, Callable]:
    """Create partial applications

    Parameters
    ----------
    base_enchantment : Callable
        The base enchantment that needs (power, element, target)

    Returns
    -------
    Dict[str, Callable]
        The specialized enchantments
    """

    return {
        "fire_enchant": partial(base_enchantment, 50, "fire"),
        "ice_enchant": partial(base_enchantment, 50, "ice"),
        "lightning_enchant": partial(base_enchantment, 50, "lightning")
    }


@lru_cache(maxsize=128)
def memoized_fibonacci(n: int) -> int:
    """Cached fibonacci

    Parameters
    ----------
    n : int
        The index of the fibonacci number to calculate

    Returns
    -------
    int
        The fibonacci number
    """

    if n < 2:
        return n
    return memoized_fibonacci(n - 2) + memoized_fibonacci(n - 1)


def spell_dispatcher() -> Callable:
    """Create single dispatch system

    Returns
    -------
    Callable
        The dispatched cast function
    """

    @singledispatch
    def cast(_: Any) -> str:
        raise ValueError("Unsupported spell type")

    @cast.register
    def _(damage: int) -> str:
        return f"{damage} damage dealt"

    @cast.register
    def _(spell: str) -> str:
        return f"Enchantment {spell} casted"

    @cast.register
    def _(spells: list) -> str:
        return f"Spells {', '.join(map(str, spells))} casted"

    return cast


if __name__ == "__main__":
    print()
    print("Testing spell reducer...")
    powers = [6, 10, 40]
    print("Sum:", spell_reducer(powers, "add"))
    print("Product:", spell_reducer(powers, "multiply"))
    print("Max:", spell_reducer(powers, "max"))
    # print("Min:", spell_reducer(powers, "min"))
    print()

    print("Testing memoized fibonacci...")
    for i in [10, 15]:
        print(f"Fib({i}): {memoized_fibonacci(i)}")
    # print()

    # print("Testing partial enchanter...")
    # specialized = partial_enchanter(lambda power, element, target: (
    #     f"{element} spell of {power} power launched on {target}"
    # ))
    # print(specialized["fire_enchant"]("enemy"))
    # print(specialized["ice_enchant"]("enemy"))
    # print(specialized["lightning_enchant"]("enemy"))
    # print()

    # print("Testing spell dispatcher...")
    # cast = spell_dispatcher()
    # print(cast(73))
    # print(cast("Test"))
    # print(cast(["Fireball", "Freeze", "Magic missile", "Dark blast"]))
    # print()
