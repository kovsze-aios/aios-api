from config import config
from models.house import House
from services.sql_db_service import SqlDbService

_HOUSES_QUERY = (
    "SELECT house_name AS houseName, "
    "house_price AS housePrice, "
    "down_payment_percent AS downPaymentPercent "
    "FROM houses"
)


class HouseRepository:
    def __init__(self, db_service: SqlDbService):
        self._db_service = db_service

    def get_houses(self) -> list[House]:
        if config.use_db:
            rows = self._db_service.load_data_set(_HOUSES_QUERY)
            return [House(**row) for row in rows]
        return self._hardcoded_houses()

    @staticmethod
    def _hardcoded_houses() -> list[House]:
        return [
            House(houseName="Maple Cottage", housePrice=350000, downPaymentPercent=0.1),
            House(houseName="Riverside Villa", housePrice=785000, downPaymentPercent=0.2),
            House(houseName="Downtown Loft", housePrice=455000, downPaymentPercent=0.15),
            House(houseName="Hilltop Estate", housePrice=1250000, downPaymentPercent=0.25),
            House(houseName="Suburban Ranch", housePrice=289000, downPaymentPercent=0.05),
        ]
