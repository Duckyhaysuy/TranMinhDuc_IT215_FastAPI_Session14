from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
import services
from database import engine, get_db, Base


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Game Store API", description="API quản lý game với FastAPI + MySQL")

@app.get("/")
def read_root():
    return {"message": "API đang chạy"}


@app.get("/games", response_model=List[schemas.GameOut])
def read_games(db: Session = Depends(get_db)):
    return services.get_games(db)


@app.get("/games/search", response_model=List[schemas.GameOut])
def search_games(
    genre: str = Query(..., description="Từ khóa thể loại cần tìm"),
    db: Session = Depends(get_db),
):
    return services.search_games_by_genre(db, genre)


@app.get("/games/filter", response_model=List[schemas.GameOut])
def filter_games(
    developer: str = Query(..., description="Tên nhà phát triển cần lọc"),
    db: Session = Depends(get_db),
):
    return services.filter_games_by_developer(db, developer)


@app.get("/games/sort", response_model=List[schemas.GameOut])
def sort_games_api(
    sort_by: str = Query("price", description="price hoặc release_year"),
    order: str = Query("desc", description="asc hoặc desc"),
    db: Session = Depends(get_db),
):
    return services.sort_games(db, sort_by, order)


@app.get("/games/stats", response_model=List[schemas.GenreStat])
def stats_games(db: Session = Depends(get_db)):
    return services.stats_by_genre(db)

@app.get("/games/{game_id}", response_model=schemas.GameOut)
def read_game(game_id: int, db: Session = Depends(get_db)):
    db_game = services.get_game_by_id(db, game_id)
    if not db_game:
        raise HTTPException(status_code=404, detail="Không tìm thấy game")
    return db_game


@app.post("/games", response_model=schemas.GameOut)
def create_game(game: schemas.GameCreate, db: Session = Depends(get_db)):
    return services.create_game(db, game)


@app.put("/games/{game_id}", response_model=schemas.GameOut)
def update_game(game_id: int, game: schemas.GameUpdate, db: Session = Depends(get_db)):
    db_game = services.update_game(db, game_id, game)
    if not db_game:
        raise HTTPException(status_code=404, detail="Không tìm thấy game")
    return db_game


@app.delete("/games/{game_id}")
def delete_game(game_id: int, db: Session = Depends(get_db)):
    db_game = services.delete_game(db, game_id)
    if not db_game:
        raise HTTPException(status_code=404, detail="Không tìm thấy game")
    return {"message": "Xóa game thành công"}
