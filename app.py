from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from external import fetch_product
from flask_migrate import Migrate

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///stock.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# MODEL
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    barcode = db.Column(db.String(50))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "quantity": self.quantity,
            "price": self.price,
            "barcode": self.barcode
        }

with app.app_context():
    db.create_all()

# GET ALL
@app.route("/products", methods=["GET"])
def get_products():
    items = Product.query.all()
    return jsonify([i.to_dict() for i in items])

# CREATE
@app.route("/products", methods=["POST"])
def add_product():
    data = request.json

    p = Product(
        name=data["name"],
        quantity=data.get("quantity", 0),
        price=data.get("price", 0),
        barcode=data.get("barcode")
    )

    db.session.add(p)
    db.session.commit()
    return jsonify(p.to_dict()), 201

# UPDATE
@app.route("/products/<int:id>", methods=["PATCH"])
def update_product(id):
    p = Product.query.get_or_404(id)
    data = request.json

    p.name = data.get("name", p.name)
    p.quantity = data.get("quantity", p.quantity)
    p.price = data.get("price", p.price)

    db.session.commit()
    return jsonify(p.to_dict())

# DELETE
@app.route("/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    p = Product.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"message": "deleted"})


@app.route("/scan/<barcode>")
def scan(barcode):
    product = fetch_product(barcode)

    if not product:
        return jsonify({"error": "not found"}), 404

    return jsonify({"name": product})