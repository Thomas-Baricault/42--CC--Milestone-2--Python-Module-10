#!/usr/bin/python3

from typing import Callable, List


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Combine two spells

    Parameters
    ----------
    spell1 : Callable
        The first spell
    spell2 : Callable
        The second spell

    Returns
    -------
    Callable
        The combined spells
    """

    return lambda *args, **kwargs: (
        spell1(*args, **kwargs),
        spell2(*args, **kwargs)
    )


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Amplify spell power

    Parameters
    ----------
    base_spell : Callable
        The spell to amplify
    multiplier : int
        The multiplier

    Returns
    -------
    Callable
        The amplified spell
    """

    return lambda *args, **kwargs: base_spell(*args, **kwargs) * multiplier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """Cast spell conditionally

    Parameters
    ----------
    condition : Callable
        The function used as condition
    spell : Callable
        The spell

    Returns
    -------
    Callable
        The conditional spell
    """

    return lambda *args, **kwargs: (
        spell(*args, **kwargs)
        if condition(*args, **kwargs) else
        "Spell fizzled"
    )


def spell_sequence(spells: List[Callable]) -> Callable:
    """Create spell sequence

    Parameters
    ----------
    spells : List[Callable]
        The sequence of spells to call

    Returns
    -------
    Callable
        The sequenced spell
    """

    return lambda *args, **kwargs: [
        spell(*args, **kwargs)
        for spell in spells
    ]


def mul10(n: int) -> int:
    """Multiply a number by 10

    Parameters
    ----------
    n : int
        The number to multiply

    Returns
    -------
    int
        The multiplication result
    """

    return n * 10


if __name__ == "__main__":
    print()
    print("Testing spell combiner...")
    s0, s1 = spell_combiner(
        lambda s: f"Fireball hits {s}",
        lambda s: f"Heals {s}"
    )("Dragon")
    print(f"Combined spell result: {s0}, {s1}")
    print()

    print("Testing power amplifier...")
    amplified = power_amplifier(mul10, 3)
    x = 1
    print(f"Original: {mul10(x)}, Amplified: {amplified(x)}")
    # print()

    # print("Testing conditional caster...")
    # spell = lambda s: s.upper()
    # condition = lambda s: len(s) == 4
    # conditional_spell = conditional_caster(condition, spell)
    # print(conditional_spell("fire"))
    # print(conditional_spell("fireball"))
    # print()

    # print("Testing spell sequence...")
    # print(spell_sequence([
    #     lambda: "Fireball!",
    #     lambda: "Magic missile!",
    #     lambda: "Freeze!",
    #     lambda: "Dark blast!"
    # ])())
    # print()
