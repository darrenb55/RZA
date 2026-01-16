from pandas.conftest import nullable_string_dtype

from app import db

class User(db.Model):
    __tablename__ = "customer"
    userid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(45), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    dateOfBirth = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(45), nullable=False)

    def __repr__(self):
        return f"Customer:{self.username}"

    def __init__(self, username, password, dateOfBirth, email):
        self.username = username
        self.password = password
        self.dateOfBirth = dateOfBirth
        self.email = email
class Order(db.Model):
    __tablename__ = "order"
    orderId = db.Column(db.Integer,primary_key=True)
    customer_id = db.Column(db.Integer , db.ForeignKey("customer.customer_id"),nullable=False)
    customerId = db.Column(db.Integer, nullable=False)
    productId = db.Column(db.Integer, nullable=False)
    def __repr__(self):
        return f"Order:{self.order}"

    def __init__(self, orderId, customerId, productId):
        self.orderId = orderId
        self.customerId = customerId
        self.productId = productId
class OrderDetails(db.Model):
    __tablename__ = "orderDetails"

    orderId = db.Column(db.Integer,primary_key=True)
    productId = db.Column(db.Integer, nullable=False)
    quantity = db.Column(db.Integer,nullable=False)
    order = db.relationship("Order" , foreign_keys=[orderId])
    product = db.relationship("Product" , foreign_keys=[productId])
    def __repr__(self):
        return f"Order Details:{self.order}"

    def __init__(self, orderId, productId , quantity):
        self.orderId = orderId
        self.productId = productId
        self.quantity = quantity
class Product(db.Model):
    __tablename__ = "product"
    productId = db.Column(db.Integer,primary_key=True)
    orderId = db.Column(db.Integer, nullable=False)
    productDescription = db.Column(db.text, nullable=False)
    productPrice = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"Product:{self.order}"

    def __init__(self, productID, orderId , productDescription , productPrice):
        self.productPrice = productPrice
        self.orderId = orderId
        self.productDescription = db.Column
        self.productPrice = productPrice
