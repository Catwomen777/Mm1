from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, ForeignKey, Date, Table
from datetime import date
from typing import List


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
db = SQLAlchemy(app)



class Base(DeclarativeBase):
    pass


Service_tickets = db.Table(
    'service_tickets',
    Base.metadata,
    db.Column('ticket_id', db.ForeignKey('service_tickets')), 
    db.Column('customer_id', db.ForeignKey('.customer_id')),
    db.Column('product_id', db.ForeignKey('products.product_id')),
    db.Column('mechanic_id', db.ForeignKey('mechanics.mechanic_id'))
    )

class Customers(Base):
    __tablename__ = 'customers'
    customer_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    address: Mapped[str] = mapped_column(String(200), nullable=True)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    
    service_tickets: Mapped[List[ServiceTickets]] = db.relationship("ServiceTickets",back_populates="customer")  # Commented out, as "orders" is undefined

class ServiceTickets(Base):
    __tablename__ = 'service_tickets'
    ticket_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey('customers.customer_id'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.product_id'), nullable=False)  # Commented out, as "products" is undefined
    issue_description: Mapped[str] = mapped_column(String(500), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default='Open')
    created_at: Mapped[Date] = mapped_column(Date, nullable=False)
    updated_at: Mapped[Date] = mapped_column(Date, nullable=True)
    mechanic_id: Mapped[int] = mapped_column(ForeignKey('mechanics.mechanic_id'), nullable=True)
    total_cost: Mapped[float] = mapped_column(Float, nullable=True)
   
    customer: Mapped["customers"] = db.relationship(back_populates="service_tickets")  # Commented out, as back_populates not defined
    products: Mapped["products"] = db.relationship(back_populates="service_tickets")   # Commented out, as "products" is undefined
    mechanic: Mapped["mechanics"] = db.relationship(back_populates="service_tickets")


class Mechanics(Base):
    __tablename__ = 'mechanics'
    mechanic_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    specialization: Mapped[str] = mapped_column(String(100), nullable=True)
    
    service_tickets: Mapped[List["ServiceTickets"]] = db.relationship("ServiceTickets",back_populates="mechanic")   

class Inventory(Base):
    __tablename__ = 'inventory'
    inventory_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    quantity_in_stock: Mapped[int] = mapped_column(Integer, nullable=False)
    
    service_tickets: Mapped[List["ServiceTickets"]] = db.relationship("ServiceTickets",back_populates="inventory") 
    
    with app.app_context():
        db.create_all()
    
    