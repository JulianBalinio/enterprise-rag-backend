from pydantic import BaseModel, Field

class PreguntaUser(BaseModel):
  usuario_id: int
  mensaje: str = Field(min_length=1, max_length=150)
