from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///visits.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class CityVisit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    town = db.Column(db.String(100), nullable=False)
    visit_date = db.Column(db.Date, nullable=False)



with app.app_context():
    db.create_all()


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':

        city_name = request.form.get('town')
        date_str = request.form.get('visit_date')

        if city_name and date_str:

            new_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            new_visit = CityVisit(town=city_name, visit_date=new_date)

            try:
                db.session.add(new_visit)
                db.session.commit()
                return redirect(url_for('index'))
            except Exception as e:
                return f"Ошибка при сохранении: {e}"


    visits = CityVisit.query.order_by(CityVisit.visit_date.desc()).all()
    return render_template('index.html', visits=visits)


@app.route('/clear', methods=['POST'])
def clear_list():
    try:
        db.session.query(CityVisit).delete()
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Ошибка при очистке: {e}")

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run()