from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate_contact(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')

        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        if (self.contact_type == ContactType.telepathic and
                self.witness_count < 3):
            raise ValueError("Telepathic contact requires at "
                             "least 3 witnesses")

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) should "
                             "include received messages")
        return self


def main() -> None:
    print("Alien Contact Log Validation\n"
          "======================================")
    try:
        AC1 = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.radio,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            timestamp=datetime(2026, 1, 1, 1, 1),
            message_received="Greetings from Zeta Reticuli"
        )
        print("Valid contact report:")
        print(f"ID: {AC1.contact_id}"
              f"\nType: {AC1.contact_type.value}"
              f"\nLocation: {AC1.location}"
              f"\nSignal: {AC1.signal_strength}/10"
              f"\nDuration: {AC1.duration_minutes} minutes"
              f"\nWitnesses: {AC1.witness_count}")
        if AC1.message_received:
            print(f"Message: '{AC1.message_received}'\n")
    except ValidationError as e:
        print(e.errors()[0]["msg"])

    print("======================================")
    try:
        AlienContact(
            contact_id="AC_2024_002",
            contact_type=ContactType.telepathic,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            timestamp=datetime(2026, 1, 1, 1, 1),
            message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
