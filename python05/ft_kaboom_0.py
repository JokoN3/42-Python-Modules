import alchemy.grimoire


def main() -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    res: str = alchemy.grimoire.light_spell_record("Fantasy",
                                                   "Earth, wind and fire")
    print("Testing record light spell: ", end="")
    print(res)


if __name__ == "__main__":
    main()
