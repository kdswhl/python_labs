from app import app, CityVisit

with app.app_context():
    items = CityVisit.query.all()
    for item in items:
        print(f"Город: {item.town}, Дата: {item.visit_date}")