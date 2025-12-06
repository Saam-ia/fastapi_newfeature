from typing import Optional, Union

from pydantic import BaseModel, Field


class UserAPI(BaseModel):
    id: Optional[Union[int, str]] = Field(None)
    name: str = Field(...)
    username: str = Field(...)
    email: str = Field(...)
    password: str = Field(...)
    image: str = Field(None)

    @property
    def object_id_to_str(self):
        if self.id is not None:
            self.id = str(self.id)
        return self
