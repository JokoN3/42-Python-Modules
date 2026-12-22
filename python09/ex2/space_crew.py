from datetime import datetime
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        has_leader = any(crewmate.rank in (Rank.commander, Rank.captain)
                         for crewmate in self.crew)
        if not has_leader:
            raise ValueError("Must have at least one Commander or Captain")

        if self.duration_days > 365:
            experienced = sum(
                1 for crewmate in self.crew if crewmate.years_experience >= 5)
            if experienced * 2 < len(self.crew):
                raise ValueError("Long missions (> 365 days) need 50%"
                                 " experienced crew (5+ years)")

        if not all(crewmate.is_active for crewmate in self.crew):
            raise ValueError("All crew members must be active")

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        mars_mission = SpaceMission(
            mission_name="Mars Colony Establishment",
            mission_id="M2024_MARS",
            destination="Mars",
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                CrewMember(
                    name="Sarah Connor",
                    rank=Rank.commander,
                    specialization="Mission Command",
                    member_id="001",
                    age=79,
                    years_experience=50
                ),
                CrewMember(
                    name="John Smith",
                    rank=Rank.lieutenant,
                    specialization="Navigation",
                    member_id="002",
                    age=78,
                    years_experience=49
                ),
                CrewMember(
                    name="Alice Johnson",
                    rank=Rank.commander,
                    specialization="Engineering",
                    member_id="003",
                    age=42,
                    years_experience=42
                )
            ],
            launch_date=datetime(1900, 1, 1, 1, 1),
        )
        print("Valid mission created:")
        print(f"Mission: {mars_mission.mission_name}")
        print(f"ID: {mars_mission.mission_id}")
        print(f"Destination: {mars_mission.destination}")
        print(f"Duration: {mars_mission.duration_days} days")
        print(f"Budget: ${mars_mission.budget_millions}M")
        print(f"Crew size: {len(mars_mission.crew)}")
        print("Crew members:")
        for crewmate in mars_mission.crew:
            print(f"- {crewmate.name} ({crewmate.rank.value}) - "
                  f"{crewmate.specialization}")

    except ValidationError as e:
        print(e.errors()[0]["msg"])

    print("\n=========================================")
    try:
        mars_mission2 = SpaceMission(
            mission_name="Mars Colony Establishment",
            mission_id="M2024_MARS",
            destination="Mars",
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                CrewMember(
                    name="Sarah Connor",
                    rank=Rank.cadet,
                    specialization="Mission Command",
                    member_id="001",
                    age=79,
                    years_experience=50
                ),
                CrewMember(
                    name="John Smith",
                    rank=Rank.cadet,
                    specialization="Navigation",
                    member_id="002",
                    age=78,
                    years_experience=49
                ),
                CrewMember(
                    name="Alice Johnson",
                    rank=Rank.cadet,
                    specialization="Engineering",
                    member_id="003",
                    age=42,
                    years_experience=42
                )
            ],
            launch_date=datetime(1900, 1, 1, 1, 1),
        )
        print("Valid mission created:")
        print(f"Mission: {mars_mission2.mission_name}")
        print(f"ID: {mars_mission2.mission_id}")
        print(f"Destination: {mars_mission2.destination}")
        print(f"Duration: {mars_mission2.duration_days} days")
        print(f"Budget: ${mars_mission2.budget_millions}M")
        print(f"Crew size: {len(mars_mission2.crew)}")
        print("Crew members:")
        for crewmate in mars_mission2.crew:
            print(f"- {crewmate.name} ({crewmate.rank.value}) - "
                  f"{crewmate.specialization}")
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
