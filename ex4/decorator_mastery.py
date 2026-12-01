#!/usr/bin/python3

from functools import wraps
from random import random
from time import time
from typing import Any, Callable


def spell_timer(func: Callable) -> Callable:
    """Decorator that measures function execution time"""

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print("Casting", func.__name__)
        start = time()
        res = func(*args, **kwargs)
        print(f"Spell completed in {time() - start} seconds")
        return res

    return wrapper


def power_validator(min_power: int) -> Callable:
    """Create a decorator that check if given power of a function (1st
    argument) is large enought

    Parameters
    ----------
    min_power : int
        The minimum acceptable power

    Returns
    -------
    Callable
        The created decorator
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(power, *args, **kwargs) -> str | Any:
            if power < min_power:
                return "Insufficient power for this spell"
            return func(power, *args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """Create a decorator that retries failed spells

    Parameters
    ----------
    max_attempts : int
        The retry max attempts

    Returns
    -------
    Callable
        The created decorator
    """

    def decorator(func: Callable) -> Callable:
        n = 0

        @wraps(func)
        def wrapper(*args, **kwargs) -> str | Any:
            nonlocal n
            if n == max_attempts:
                return f"Spell casting failed after {max_attempts} attempts"
            try:
                return func(*args, **kwargs)
            except Exception:
                n += 1
                print(f"Spell failed, retrying... ({n}/{max_attempts})")
                return wrapper(*args, **kwargs)

        return wrapper

    return decorator


class MageGuild:
    """A class that represent a mage guild

    StaticMethods
    -------------
    validate_mage_name(name) -> bool
        Method that checks if a mage name is valid

    Methods
    -------
    cast_spell(spell_name, power) -> str
        Cast a spell with a validation for the power sufficiency
    """

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Method that checks if a mage name is valid

        A mage name is valid if it's at least 3 characters and contains only
        letters or spaces

        Parameters
        ----------
        name : str
            The mage name

        Returns
        -------
        bool
            True if the mage name is valid, False otherwise
        """

        return len(name) >= 3 and not any(map(
            lambda c: not (c == ' ' or c.isalpha()),
            name
        ))

    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell with a validation for the power sufficiency

        Parameters
        ----------
        spell_name : str
            The spell name
        power : int
            The power used

        Returns
        -------
        str
            The result message
        """

        @power_validator(min_power=10)
        def caster(power: int) -> str:
            return f"Successfully cast {spell_name} with {power} power"

        return caster(power)


@spell_timer
def fireball() -> str:
    """Cast a fireball

    Returns
    -------
    str
        The result message
    """

    return "Fireball cast!"


@retry_spell(5)
def random_spell(proba: float) -> str:
    """Cast a random spell

    Parameters
    ----------
    proba : float
        The success probability (between 0 and 1)

    Returns
    -------
    str
        The result message
    """

    if random() > proba:
        raise Exception("Random spell failed")
    return "Random spell casted"


if __name__ == "__main__":
    print()
    print("Testing spell timer...")
    print("Result:", fireball())
    print()

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("G4nd41f"))
    print(MageGuild().cast_spell("Lightning", 15))
    print(MageGuild().cast_spell("Lightning", 7))
    # print()

    # print("Testing retry spell...")
    # print(random_spell(0.42))
    # print()
