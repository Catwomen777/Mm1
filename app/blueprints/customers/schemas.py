from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from .extensions import ma
from .models import Customer



class CustomerSchema(ma.SQLALchemyAutoSchema):
    class Meta:
        model = Customer
        load_instance = True
        
customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)
login_schema = CustomerSchema(exclude=("name", "address", "phone","password"))  