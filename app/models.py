from .extensions import db
from datetime import date


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
db = SQLAlchemy(app)



class Base(DeclarativeBase):
    pass


class Customer(db.Model):
    __tablename__ = "customers"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name  = db.Column(db.String(50), nullable=False)
    email      = db.Column(db.String(100), unique=True, nullable=False)
    phone      = db.Column(db.String(20))
    address    = db.Column(db.String(200))
    tickets    = db.relationship("ServiceTicket", back_populates="customer", cascade="all, delete-orphan")

class Mechanic(db.Model):
    __tablename__ = "mechanics"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name  = db.Column(db.String(50), nullable=False)
    email      = db.Column(db.String(100), unique=True, nullable=False)
    phone      = db.Column(db.String(20))
    specialization = db.Column(db.String(100))
    tickets    = db.relationship("ServiceTicket", back_populates="mechanic", cascade="all, delete-orphan")

class InventoryItem(db.Model):
    __tablename__ = "inventory_items"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    quantity_in_stock = db.Column(db.Integer, nullable=False, default=0)

class ServiceTicket(db.Model):
    __tablename__ = "service_tickets"
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default="open")  # open | in_progress | closed
    opened_at = db.Column(db.Date, default=date.today)

    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    mechanic_id = db.Column(db.Integer, db.ForeignKey("mechanics.id"), nullable=False)

    customer = db.relationship("Customer", back_populates="tickets")
    mechanic = db.relationship("Mechanic", back_populates="tickets")

    with app.app_context():
        db.create_all()
    
    