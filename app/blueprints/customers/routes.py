from flask import request, jsonify
from sqlalchemy import select
from marshmallow import ValidationError
from app.models import Customer, db
from app.blueprints.customers import customers_bp
from app.customers.schemas import customer_schema, customers_schema, login_schema
from app.extensions import limiter, cache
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
@limiter.limit("5 per day")
def create_customer():
    data = request.get_json()
    schema = CustomerSchema()
    try:
        customer_data = customer_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    customer = customer(customers).where(name=customer_data['name'],email=customer_data['email'], password=customer_data['password']) 
    existing_customer = db.session.execute(query).scalars().all()
    if existing_customer:
        return jsonify({"error": "Email already associated with an account."}), 400

    new_customer = Customer(**customer_data)
    db.session.add(new_customer)
    db.session.commit()

    return schema.jsonify(new_customer), 201

@customers_bp.route('/customers/<int:customer_id>', methods=['GET'])
@cache.cached(timeout=20)
@token_required
def get_customers():
        query = select(customer)
        customer = db.session.execute(query).scalars().all()

        return customers_schema.jsonify(customers), 200

@customers_bp.route('/customers/<int:customer_id>', methods=['GET'])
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

@customers_bp.route('/customers/<int:customer_id>', methods=['PUT'])
@limiter.limit("3 per month")
@token_required
def update_customer(customer_id):
    customer = db.session.get(customers, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    try:
        customer_data = customer_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in customer_data.items():
        setattr(customer, key, value)

    db.session.commit()
    return customer_schema.jsonify(customer), 200

@customers_bp.route('/customers/<int:customer_id>', methods=['DELETE'])
@token_required
def delete_customer(customer_id):
    
    customer = db.session.get(Customer, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": "Customer deleted successfully."}), 200


@customers_bp.route('/search-customers', methods=['GET'])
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
