from sqlalchemy.orm import Session
from app.data_access.restaurant_repository import get_restaurant_by_id, create_restaurant
from app.schemas.restaurant_schema import RestaurantCreate


def get_restaurant(db: Session, restaurant_id: int):
    return get_restaurant_by_id(db, restaurant_id)


def add_restaurant(db: Session, restaurant_data: RestaurantCreate):
    return create_restaurant(db, restaurant_data)