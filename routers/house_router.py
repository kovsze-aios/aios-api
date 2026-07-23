from fastapi import APIRouter, Depends

from config import config
from models.house import House
from repositories.house_repository import HouseRepository
from services.sql_db_service import SqlDbService

router = APIRouter(prefix="/houses", tags=["houses"])


def get_house_repository() -> HouseRepository:
    db_service = SqlDbService(config.db_connection_string)
    return HouseRepository(db_service)


@router.get("", response_model=list[House])
def get_houses(repository: HouseRepository = Depends(get_house_repository)) -> list[House]:
    return repository.get_houses()
