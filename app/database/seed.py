from app.database.db import SessionLocal
from app.models.models import Restaurant, MenuItem


def seed_data():
    db = SessionLocal()

    existing = db.query(Restaurant).first()
    if existing:
        print("Database already seeded.")
        db.close()
        return

    restaurant1 = Restaurant(name="Dastarhan", cuisine_type="Kazakh", city="Almaty")
    restaurant2 = Restaurant(name="Italiano", cuisine_type="Italian", city="Astana")

    db.add_all([restaurant1, restaurant2])
    db.flush()

    menu_items = [
        MenuItem(dish_name="Beshbarmak", price=2500, restaurant_id=restaurant1.id),
        MenuItem(dish_name="Kazy", price=3000, restaurant_id=restaurant1.id),
        MenuItem(dish_name="Pizza", price=3500, restaurant_id=restaurant2.id),
        MenuItem(dish_name="Pasta", price=2800, restaurant_id=restaurant2.id),
    ]

    db.add_all(menu_items)
    db.commit()
    db.close()

    print("Seed data inserted successfully.")


if __name__ == "__main__":
    seed_data()