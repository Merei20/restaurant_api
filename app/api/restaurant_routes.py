from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.business.restaurant_service import get_restaurant, add_restaurant
from app.schemas.restaurant_schema import RestaurantCreate, RestaurantResponse

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])


@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant_by_id(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = get_restaurant(db, restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant


@router.post("", response_model=RestaurantResponse)
def create_new_restaurant(restaurant_data: RestaurantCreate, db: Session = Depends(get_db)):
    return add_restaurant(db, restaurant_data)