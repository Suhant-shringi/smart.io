from pydantic import BaseModel, EmailStr, constr, conint

class StudentCreate(BaseModel):
    name: constr(min_length=2)
    email: EmailStr
    age: conint(ge=18, le=60)
    course: constr(min_length=2)

class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    course: str | None = None

class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    age: int
    course: str
    email_verified: bool

    class Config:
        orm_mode = True
