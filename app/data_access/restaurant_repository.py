from sqlalchemy.orm import Session
from app.models.models import Restaurant, MenuItem
from app.schemas.restaurant_schema import RestaurantCreate


def get_restaurant_by_id(db: Session, restaurant_id: int):
    return db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()


def create_restaurant(db: Session, restaurant_data: RestaurantCreate):
    new_restaurant = Restaurant(
        name=restaurant_data.name,
        cuisine_type=restaurant_data.cuisine_type,
        city=restaurant_data.city
    )

    db.add(new_restaurant)
    db.flush()

    for item in restaurant_data.menu_items:
        menu_item = MenuItem(
            dish_name=item.dish_name,
            price=item.price,
            restaurant_id=new_restaurant.id
        )
        db.add(menu_item)

    db.commit()
    db.refresh(new_restaurant)
    return new_restaurant