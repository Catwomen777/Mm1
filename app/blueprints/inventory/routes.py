from flask import request, jsonify
from sqlalchemy import select
from marshmallow import ValidationError
from app.models import Inventory, db
from app.blueprints.inventory import Inventory_bp
from app.extensions import limiter, cache
from .schemas import inventory_schema, items_schema




@app_inventory_bp.route('/inventory', methods=['POST'])
def create_inventory_item():
    data = request.get_json()
    
    try:
        item_data = inventory_schema.load(data)
    except ValidationError as e:
        return jsonify(e.messages), 400

    new_item = inventory(**item_data)
    db.session.add(new_item)
    db.session.commit()

    return schema.jsonify(new_item), 201

@inventory_bp.route('/inventory', methods=['GET'])
def get_inventory_items():
    query = select(inventory)
    items = db.session.execute(query).scalars().all()
    return items_schema.jsonify(items)
    

@inventory_bp.route('/inventory/<int:item_id>', methods=['GET'])
def get_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if item:
        return inventory_schema.jsonify(item), 200
    return jsonify({"error": "Inventory item not found."}), 404

@app_inventory_bp.route('/inventory/<int:item_id>', methods=['PUT'])
def update_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if not item:
        return jsonify({"error": "Inventory item not found."}), 404

    data = request.get_json()
    try:
        item_data = inventory_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in item_data.items():
        setattr(item, key, value)

    db.session.commit()
    return inventory_schema.jsonify(item), 200

@app_inventory_bp.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if not item:
        return jsonify({"error": "Inventory item not found."}), 404

    db.session.delete(item)
    db.session.commit()
    return jsonify({"message": "Inventory item deleted successfully."}), 200
