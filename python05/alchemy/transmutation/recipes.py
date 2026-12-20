from elements import create_fire
from ..elements import create_air
from ..potions import strength_potion


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to "
            f"Gold: brew '{create_air()}' and '{strength_potion()}' "
            f"mixed with '{create_fire()}'")
