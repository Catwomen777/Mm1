from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from .extensions import ma
from .models import Mechanic



class MechanicSchemas(ma.SQLALchemyAutoSchema):
    class Meta:
        model = Mechanic
        load_instance = True
        
mechanic_schema = MechanicSchema()
mechanic_schema = MechanicSchema(many=True)