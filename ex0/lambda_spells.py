#!/usr/bin/python3

from typing import Dict, List


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    """Sort magical artifacts by power

    An artifact is represented with a dict: {'name': str, 'power': int,
    'type': str}

    Parameters
    ----------
    artifacts : List[Dict]
        The artifacts to sort

    Returns
    -------
    List[Dict]
        The sorted artifacts
    """

    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True
    )


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    """Filter mages by power

    A mage is represented with a dict: {'name': str, 'power': int,
    'element': str}

    Parameters
    ----------
    mages : List[Dict]
        The mages to filter
    min_power : int
        The minimum power needed to keep the mage

    Returns
    -------
    List[Dict]
        The filtered mages
    """

    return list(filter(
        lambda mage: mage["power"] >= min_power,
        mages
    ))


def spell_transformer(spells: List[str]) -> List[str]:
    """Transform spell names

    Parameters
    ----------
    spells : List[str]
        The spells names

    Returns
    -------
    List[str]
        The modified spells
    """

    return list(map(
        lambda name: f"* {name} *",
        spells
    ))


def mage_stats(mages: List[Dict]) -> Dict:
    """Calculate statistics

    A mage is represented with a dict: {'name': str, 'power': int,
    'element': str}

    Parameters
    ----------
    List[Dict]
        The mages

    Returns
    -------
    Dict
        The stats
    """

    if len(mages) == 0:
        return {
            "max_power": 0,
            "min_power": 0,
            "avg_power": 0
        }
    powers = list(map(
        lambda mage: mage["power"],
        mages
    ))
    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": sum(powers) / len(powers)
    }


if __name__ == "__main__":
    print()
    print("Testing artifacts sorter...")
    artifacts = artifact_sorter([
        {
            "name": "Ice sword",
            "power": 73,
            "type": "ice"
        },
        {
            "name": "Crystal Orb",
            "power": 85,
            "type": "light"
        },
        {
            "name": "Holy mantel",
            "power": 42,
            "type": "light"
        },
        {
            "name": "Fire Staff",
            "power": 92,
            "type": "fire"
        }
    ])
    print(f"{artifacts[0]['name']} ({artifacts[0]['power']} power)",
          "comes before",
          f"{artifacts[1]['name']} ({artifacts[1]['power']} power)")
    print()

    print("Testing spell transformer...")
    print(" ".join(spell_transformer(["fireball", "heal", "shield"])))
    # print()

    # mages = [
    #     {
    #         "name": "Gandalf",
    #         "power": 73,
    #         "element": "grey"
    #     },
    #     {
    #         "name": "Saruman",
    #         "power": 42,
    #         "element": "white"
    #     },
    #     {
    #         "name": "Radagast",
    #         "power": 37,
    #         "element": "brown"
    #     }
    # ]

    # print("Testing power filter...")
    # print(power_filter(mages, 40))
    # print()

    # print("Testing mage stats...")
    # print(mage_stats(mages))
