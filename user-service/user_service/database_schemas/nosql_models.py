from typing import Optional

from beanie import Document


class User(Document):
    name: str
    username: str
    email: str
    password: str
    image: Optional[str] = None