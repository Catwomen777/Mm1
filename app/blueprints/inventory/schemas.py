from .extensions import ma
from .models import Customer


class ProductsInventorySchema(ma.SQLALchemyAutoSchema):
    class Meta:
        model = Product_inventory
        load_instance = True
        
product_inventory = Product_inventory()
product_inventory= Product_inventory(many=True)


