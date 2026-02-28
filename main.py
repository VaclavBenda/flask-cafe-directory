from flask import Flask, render_template, redirect, url_for
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from wtforms import StringField, URLField, SelectField
from wtforms.fields.numeric import IntegerField
from wtforms.validators import DataRequired, NumberRange, URL
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
csrf = CSRFProtect(app)


class Base(DeclarativeBase):
    pass


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cafes.db"
db = SQLAlchemy(model_class=Base)
db.init_app(app)


class Cafe(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[int] = mapped_column(Integer, nullable=False)

    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)

    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)


with app.app_context():
    db.create_all()


class CafeForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    location = StringField("Location", validators=[DataRequired()])
    seats = IntegerField("Seats", validators=[DataRequired(), NumberRange(min=5)])
    coffee_price = StringField("Coffee price", validators=[DataRequired()], render_kw={"placeholder": "e.g. £2.50"})

    map_url = URLField("Map URL", validators=[DataRequired(), URL()])
    img_url = URLField("Image URL", validators=[DataRequired(), URL()])

    has_wifi = SelectField("WiFi", choices=[(1, "Yes"), (0, "No")], coerce=int)
    has_sockets = SelectField("Sockets", choices=[(1, "Yes"), (0, "No")], coerce=int)
    has_toilet = SelectField("Toilet", choices=[(1, "Yes"), (0, "No")], coerce=int)
    can_take_calls = SelectField("Calls", choices=[(1, "Yes"), (0, "No")], coerce=int)


@app.route("/")
def home():
    cafes = db.session.execute(db.select(Cafe)).scalars().all()
    return render_template("index.html", cafes=cafes)


@app.route("/add", methods=["GET", "POST"])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        new_cafe = Cafe(name=form.name.data,
                        location=form.location.data,
                        seats=form.seats.data,
                        coffee_price=form.coffee_price.data,

                        map_url=form.map_url.data,
                        img_url=form.img_url.data,

                        has_sockets=bool(form.has_sockets.data),
                        has_wifi=bool(form.has_wifi.data),
                        has_toilet=bool(form.has_toilet.data),
                        can_take_calls=bool(form.can_take_calls.data),
                        )
        db.session.add(new_cafe)
        db.session.commit()

        return redirect(url_for('home'))
    return render_template('add.html', form=form)


@app.route("/delete/<int:cafe_id>", methods=["POST"])
def delete_cafe(cafe_id):
    cafe = db.get_or_404(Cafe, cafe_id)

    db.session.delete(cafe)
    db.session.commit()
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
