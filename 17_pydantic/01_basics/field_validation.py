from pydantic import BaseModel, field_validator, model_validator

class User(BaseModel):
    username:str

    @field_validator("username")
    @classmethod
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters.")
        return v

class SignUpData(BaseModel):
    password: str
    confirm_password:str

    @model_validator(mode="after") # mode="after": runs once every field is validated
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match.")
        return self