from pydantic import BaseModel
from typing import List


class MenuItemBase(BaseModel):
    dish_name: str
    price: int


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemResponse(MenuItemBase):
    id: int

    class Config:
        from_attributes = True


class RestaurantBase(BaseModel):
    name: str
    cuisine_type: str
    city: str


class RestaurantCreate(RestaurantBase):
    menu_items: List[MenuItemCreate] = []


class RestaurantResponse(RestaurantBase):
    id: int
    menu_items: List[MenuItemResponse] = []

    class Config:
        from_attributes = True