from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    lowercase_ingredients: str = ingredients.lower()
    allowed: list[str] = light_spell_allowed_ingredients()
    if any(item in lowercase_ingredients for item in allowed):
        return (f"{ingredients} - VALID")
    return (f"{ingredients} - INVALID")
