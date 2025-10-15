from flask import request, jsonify
from sqlalchemy import select
from marshmallow import ValidationError
from app.models import Customer, db
from . import customers_bp
from .schemas import customer_schema, customers_schema, login_schema
from app.extensions import limiter
from app.utils.util import encode_token, token_required

@customers_bp.route('/login', methods=['POST'])
def login():
    
    try:
    
        credentials = login_schema.load(request.json)
        email = credentials.get('email')
        password = credentials.get('password')
    
    except ValidationError as e:
        return jsonify(e.messages), 400
    
    query = select(Customer).where(Customer.email == email)
    customer = db.session.execute(query).scalars().first()
    
    if customer and customer.password == password:
        token = encode_token(customer.customer_id)
        response = {
        
        "status" : "success",
        "message" : "Login successful",
        "token" : token
    }
    
        return jsonify({"token": token}), 200
    else:
        return jsonify({"error": "Invalid email or password."}), 401
    
   


@customers_bp.route('/customers', methods=['POST'])
@limiter.limit("5 per minute")
def create_customer():
    
    data = request.get_json() or {}
    try:
        customer = customer_schema.load(data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    db.session.add(customer)
    db.session.commit()
    return customer_schema.jsonify(customer), 201

@customers_bp.route("/", methods=["GET"])
def list_customers():
    
    items = db.session.execute(select(Customer)).scalars().all()
    return customers_schema.jsonify(items), 200

@customers_bp.route('/<int:customer_id>', methods=['GET'])
@cache.cached(timeout=20)
@token_required
def get_customers():
        query = select(customer)
        customer = db.session.execute(query).scalars().all()

        return customers_schema.jsonify(customers), 200

@customers_bp.route('/<int:customer_id>', methods=['GET'])
@cache.cached(timeout=30)
@token_required
def get_customer(customer_id):
    customer = db.session.get(Customers, customer_id)
    
    try:
        customer_id = request.args.get['customer_id']
        query = select(Customer).where(Customer.customer_id == customer_id)
        customer_data = db.paginate(query).scalars().first()
        
    except:
        query = select(Customer).where(Customer.customer_id == customer_id)
        customer_data = db.session.execute(query).scalars().first()
        return customer_schema.jsonify(customer_data), 200
        
        

    if member:
        return member_schema.jsonify(member), 200
    return jsonify({"error": "Member not found."}), 404

@customers_bp.route('/<int:customer_id>', methods=['PUT'])
@limiter.limit("3 per month")
@token_required
def update_customer(customer_id):
    
    customer = db.session.get(Customer, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found"}), 404

    data = request.get_json() or {}
    try:
        customer = customer_schema.load(data, instance=customer, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    db.session.commit()
    return customer_schema.jsonify(customer), 200

@customers_bp.route('/<int:customer_id>', methods=['DELETE'])
@token_required
def delete_customer(customer_id):
    
    customer = db.session.get(Customer, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": "Customer deleted successfully."}), 200


@customers_bp.route('/<int:search-customers', methods=['GET'])
def search_customers():
    name = request.args.get('name')
    email = request.args.get('email')

    query = select(Customer)
    if name:
        query = query.where(Customer.name.ilike(f'%{name}%'))
    if email:
        query = query.where(Customer.email.ilike(f'%{email}%'))

    customers = db.session.execute(query).scalars().all()
    return customers_schema.jsonify(customers), 200
   

with app.app_context():
    db.create_all()

app.run()
