from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank = Field(...)
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime = Field(...)
    duration_days: int = Field(..., ge=1, le=3650)
    crew: list[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validation(self) -> 'SpaceMission':
        if not self.mission_id.startswith('M'):
            raise ValueError("Mission ID must start with 'M'")
        has_leader = any(
            c.rank in (Rank.captain, Rank.commander)
            for c in self.crew
        )
        if not has_leader:
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            experienced = sum(1 for c in self.crew if c.years_experience > 5)
            if experienced / len(self.crew) < 0.5:
                raise ValueError("Long missions (> 365 days) need 50% experienced crew (5+ years)")
        for c in self.crew:
            if not c.is_active:
                raise ValueError("All crew members must be active")
        return self



def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        m = SpaceMission(
            mission_id = "M2024_MARS",
            mission_name = "Mars Colony Establishment",
            destination = "Mars",
            launch_date = "2024-01-15T10:30:00", # type: ignore
            duration_days = 900,
            crew = [CrewMember(member_id="qwfq", name="Sarah Connor",
                    rank="commander", age=45, specialization="Mission Command", years_experience=10, is_active=True),
                    CrewMember(member_id="qooad", name="John Smith",
                    rank="lieutenant", age=65, specialization="Navigation", years_experience=12, is_active=True),
                    CrewMember(member_id="qdwfq", name="Alice Johnson",
                    rank="officer", age=35, specialization="Engineering", years_experience=6, is_active=True)],
            mission_status = "planned",
            budget_millions = 2500.0
            )
        print("Valid mission created:")
        print(f"Mission: {m.mission_name}")
        print(f"ID: {m.mission_id}")
        print(f"Destination: {m.destination}")
        print(f"Duration: {m.duration_days} days")
        print(f"Budget: {m.budget_millions}M")
        print(f"Crew size: {len(m.crew)}")
        for member in m.crew:
            print(f"- {member.name} ({member.rank.value}) - {member.specialization}")
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])
    print("=======================================")
    try:
        m = SpaceMission(
            mission_id = "M2024_MARS",
            mission_name = "Mars Colony Establishment",
            destination = "Mars",
            launch_date = "2024-01-15T10:30:00", # type: ignore
            duration_days = 900,
            crew = [CrewMember(member_id="qwfq", name="Sarah Connor",
                    rank="officer", age=45, specialization="Mission Command", years_experience=10, is_active=True),
                    CrewMember(member_id="qooad", name="John Smith",
                    rank="lieutenant", age=65, specialization="Navigation", years_experience=12, is_active=True),
                    CrewMember(member_id="qqewfq", name="Alice Johnson",
                    rank="officer", age=35, specialization="Engineering", years_experience=6, is_active=True)],
            mission_status = "planned",
            budget_millions = 2500.0
            )
        print("Valid mission created:")
        print(f"Mission: {m.mission_name}")
        print(f"ID: {m.mission_id}")
        print(f"Destination: {m.destination}")
        print(f"Duration: {m.duration_days}")
        print(f"Budget: {m.budget_millions}")
        print(f"Crew size: {len(m.crew)}")
        for member in m.crew:
            print(f"- {member.name} ({member.rank}) - {member.specialization}")
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()

