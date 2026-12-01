from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str | None = Field(default=None, pattern=r"^\+?[0-9]{9,15}$", description="Phone number must be between 9 and 15 digits, optionally starting with a '+'")

class UserOut(UserCreate):
    id: int
    is_active: bool
    created_at: datetime

    # This configuration allows Pydantic to populate the model from ORM objects, enabling seamless integration with SQLAlchemy models.
    model_config = {"from_attributes": True}
