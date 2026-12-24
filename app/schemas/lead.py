from pydantic import BaseModel, Field, field_validator

class LeadCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    phone: str = Field(
        min_length=10,
        max_length=10
    )

    course: str = Field(
        min_length=2,
        max_length=100
    )

    @field_validator("name", "course")
    @classmethod
    def clean_text(cls, value):
        return value.strip()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not value.isdigit():
            raise ValueError(
                "Phone must contain digits only"
            )
        return value