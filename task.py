from pydantic import BaseModel, EmailStr, ValidationError, field_validator


class User(BaseModel):
    username: str
    email: EmailStr

    @field_validator("username")
    @classmethod
    def no_spaces(cls, v: str) -> str:
        if " " in v:
            raise ValueError("Username не повинен містити пробілів")
        return v


# Тест 1: неправильний email
try:
    user = User(
        username="nikita",
        email="nikita.gmail.com"
    )
except ValidationError as e:
    print("Помилка для email:")
    print(e)


print("-" * 50)

# Тест 2: username з пробілом
# try:
#     user = User(
#         username="nikita leb",
#         email="nikita@gmail.com"
#     )
# except ValidationError as e:
#     print("Помилка для username:")
#     print(e)