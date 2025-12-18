from app import db

class Product(db.model):
    product_id = db.column(db.Integer, primary_key = True)
    name = db.column(db.String(100),nullable=False)  
    price=db.column(db.Numeric(10,2))