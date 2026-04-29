from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime = Field(...)
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType = Field(...)
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def check_rules(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with AC")
        if self.contact_type == ContactType.physical:
            if not self.is_verified:
                raise ValueError("Physical contact reports must be verified")
        if self.contact_type == ContactType.telepathic:
            if not self.witness_count >= 3:
                raise ValueError("Telepathic contact requires "
                                 "at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signal must include a message!")
        return self


def main() -> None:
    try:
        a = AlienContact(
                contact_id="AC_2024_001",
                timestamp="2024-01-15T10:30:00",  # type: ignore
                location="Area 51, Nevada",
                contact_type="radio",  # type: ignore
                signal_strength=8.5,
                duration_minutes=45,
                witness_count=5,
                message_received="Greetings from Zeta Reticuli",
            )
        print("Alien Contact Log Validation")
        print("======================================")
        print("Valid contact report:")
        print(f"ID: {a.contact_id}")
        print(f"Type: {a.contact_type.value}")
        print(f"Location: {a.location}")
        print(f"Duration: {a.duration_minutes} minutes")
        print(f"Signal: {a.signal_strength}/10")
        print(f"Witnesses: {a.witness_count}")
        print(f"Message: {a.message_received}")
        try:
            a = AlienContact(
                contact_id="AC_2024_001",
                timestamp="2024-01-15T10:30:00",  # type: ignore
                location="Area 51, Nevada",
                contact_type="telepathic",  # type: ignore
                signal_strength=8.5,
                duration_minutes=45,
                witness_count=1,
                message_received="Greetings from Zeta Reticuli",
            )
        except ValidationError as e:
            print("\n======================================")
            print("Expected validation error:")
            print(e.errors()[0]["msg"])
    except ValidationError as e:
        print("\n======================================")
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
