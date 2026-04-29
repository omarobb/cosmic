from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime = Field(...)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    try:
        s = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            last_maintenance="2024-01-15T10:30:00",  # type: ignore
            power_level=85.5,
            oxygen_level=92.3,
            is_operational=True,
            notes='you'
        )
        status = "Operational" if s.is_operational else "Offline"

        print(f"ID: {s.station_id}")
        print(f"Name: {s.name}")
        print(f"Crew: {s.crew_size} people")
        print(f"Power: {s.power_level}%")
        print(f"Oxygen: {s.oxygen_level}%")
        print(f"Status: {status}")
        print("========================================")
        try:
            s = SpaceStation(
                station_id="ISS001",
                name="International Space Station",
                crew_size=61,
                last_maintenance="2024-01-15T10:30:00",  # type: ignore
                power_level=85.5,
                oxygen_level=92.3,
                is_operational=True,
                notes='you'
            )
        except ValidationError as e:
            print("Expected validation error:")
            print(e.errors()[0]['msg'])

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
