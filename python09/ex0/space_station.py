from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(max_length=200, default=None)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    try:
        iss = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            is_operational=True,
            last_maintenance=datetime(2026, 1, 1, 1, 1)
        )
        print("Valid station created:")
        print(f"ID: {iss.station_id}")
        print(f"Name: {iss.name}")
        print(f"Crew: {iss.crew_size} people")
        print(f"Power: {iss.power_level}%")
        print(f"Oxygen: {iss.oxygen_level}%")
        if iss.is_operational:
            print("Status: Operational")
        else:
            print("Status: Nonoperational")
    except ValidationError as e:
        print(f"Error: {e}")

    print("\n========================================")
    try:
        invalid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            is_operational=True,
            last_maintenance=datetime(2026, 1, 1, 1, 1)
        )
        print(f"{invalid_station}")
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
