from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = \
'postgresql://postgres:YOUR_PASSWORD@localhost:5432/inventory_db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route('/')
def home():
    return "Inventory Management System Running"


@app.route('/add-product', methods=['POST'])
def add_product():
    data = request.json

    query = """
    INSERT INTO products (name, price)
    VALUES (:name, :price)
    """

    db.session.execute(
        text(query),
        {
            "name": data['name'],
            "price": data['price']
        }
    )
    db.session.commit()

    return jsonify({"message": "Product added"})


# 👇 MUST BE LAST
if __name__ == '__main__':
    app.run(debug=True)
