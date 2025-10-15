from app.extensions import ma
from app.models import InventoryItem

class InventorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = InventoryItem
        load_instance = True

inventory_schema = InventorySchema()
inventory_schema = InventoryItem(many=True)

