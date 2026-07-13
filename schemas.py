from pydantic import BaseModel


class GameBase(BaseModel):
    game_name: str
    developer: str
    genre: str
    price: float
    release_year: int


class GameCreate(GameBase):
    pass


class GameUpdate(GameBase):
    pass


class GameOut(GameBase):
    id: int
    class Config:
        from_attributes = True


class GenreStat(BaseModel):
    genre: str
    total: int
