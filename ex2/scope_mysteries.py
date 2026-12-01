#!/usr/bin/python3

from typing import Any, Callable, Dict


def mage_counter() -> Callable:
    """Create a counting closure

    Returns
    -------
    Callable
        A function that counts how many times it's been called
    """

    count: int = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    """Create power accumulator

    Parameters
    ----------
    initial_power : int
        The initial power accumulated

    Returns
    -------
    Callable
        A function that accumulate power and returns the total
    """

    power: int = initial_power

    def accumulate(quantity: int) -> int:
        nonlocal power
        power += quantity
        return power

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable:
    """Create enchantment functions

    Parameters
    ----------
    enchantment_type : str
        The enchantment

    Returns
    -------
    Callable
        A function that applies the specified enchantment
    """

    return lambda item: f"{enchantment_type} {item}"


def memory_vault() -> Dict[str, Callable]:
    """Create a memory management system

    Returns
    -------
    Dict[str, Callable]
        A dict with 'store' and 'recall' functions
    """

    memory: Dict[Any, Any] = {}

    def store(key: Any, value: Any) -> None:
        memory[key] = value

    def recall(key: Any) -> str | Any:
        if key in memory:
            return memory[key]
        return "Memory not found"

    return {
        "store": store,
        "recall": recall
    }


if __name__ == "__main__":
    print()
    print("Testing mage counter...")
    counter = mage_counter()
    for i in range(3):
        print(f"Call {i + 1}: {counter()}")
    print()

    print("Testing emchantment factory...")
    factory = enchantment_factory("Flaming")
    print(factory("Sword"))
    factory = enchantment_factory("Frozen")
    print(factory("Shield"))
    # print()

    # print("Testing spell accumulator...")
    # accumulator = spell_accumulator(12)
    # for power in [73, 37, 42]:
    #     print(f"Add {power}: {accumulator(power)}")
    # print()

    # print("Testing memory vault...")
    # memory = memory_vault()
    # memory["store"](73, 42)
    # memory["store"](37, 21)
    # for key in [73, 42, 37, 21]:
    #     print(f"Call memory at '{key}':", memory["recall"](key))
