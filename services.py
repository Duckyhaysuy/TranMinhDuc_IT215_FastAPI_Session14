
from sqlalchemy.orm import Session
from sqlalchemy import func

import models
import schemas


def get_games(db: Session):
    return db.query(models.Game).all()


def get_game_by_id(db: Session, game_id: int):
    return db.query(models.Game).filter(models.Game.id == game_id).first()


def create_game(db: Session, game: schemas.GameCreate):
    db_game = models.Game(**game.dict())
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game


def update_game(db: Session, game_id: int, game_data: schemas.GameUpdate):
    db_game = get_game_by_id(db, game_id)
    if not db_game:
        return None

    for key, value in game_data.dict().items():
        setattr(db_game, key, value)

    db.commit()
    db.refresh(db_game)
    return db_game


def delete_game(db: Session, game_id: int):
    db_game = get_game_by_id(db, game_id)
    if not db_game:
        return None

    db.delete(db_game)
    db.commit()
    return db_game


def search_games_by_genre(db: Session, keyword: str):

    return (db.query(models.Game).filter(models.Game.genre.ilike(f"%{keyword}%")).all())


def filter_games_by_developer(db: Session, developer: str):

    return (db.query(models.Game).filter(models.Game.developer.ilike(f"%{developer}%")).all())


def sort_games(db: Session, sort_by: str = "price", order: str = "desc"):

    valid_fields = {
        "price": models.Game.price,
        "release_year": models.Game.release_year,
    }

    column = valid_fields.get(sort_by, models.Game.price)

    if order == "asc":
        query = db.query(models.Game).order_by(column.asc())
    else:
        query = db.query(models.Game).order_by(column.desc())

    return query.all()


def stats_by_genre(db: Session):

    results = (db.query(models.Game.genre, func.count(models.Game.id).label("total")).group_by(models.Game.genre).all())
    return [{"genre": genre, "total": total} for genre, total in results]
