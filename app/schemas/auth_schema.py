from pydantic import BaseModel


class FirebaseLoginRequest(BaseModel):
    id_token: str