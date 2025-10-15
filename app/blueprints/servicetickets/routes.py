from flask import request, jsonify
from sqlalchemy import select
from app.extensions import db, limiter, cache
from app.models import ServiceTicket
from . import service_tickets_bp
from .schemas import ticket_schema, tickets_schema
from marshmallow import ValidationError
from utils.util import encode_token

@service_tickets_bp.route('/login', methods=['POST'])
def login():
    
    try:
    
        credentials = login_schema.load(request.json)
        email = credentials.get('email')
        password = credentials.get('password')
    
    except ValidationError as e:
        return jsonify(e.messages), 400
    
    query = select(customers).where(customers.email == email)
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



@service_tickets_bp.route('/service_tickets', methods=['POST'])
@limiter.limit("10 per minute")
def create_ticket():
    data = request.get_json() or {}
    try:
        ticket = ticket_schema.load(data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    db.session.add(ticket)
    db.session.commit()
    return ticket_schema.jsonify(ticket), 201



@service_tickets_bp.route('/service_tickets', methods=['GET'])
@cache.cached(timeout=60)
def get_service_tickets():
    query = select(service_tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)

@service_tickets_bp.route("/", methods=["GET"])
@cache.cached(timeout=30, query_string=True)
def list_tickets():
    tickets = db.session.execute(select(ServiceTicket)).scalars().all()
    return tickets_schema.jsonify(tickets), 200

@service_tickets_bp.route("/<int:ticket_id>", methods=["GET"])
def get_ticket(ticket_id):
    ticket = db.session.get(ServiceTicket, ticket_id)
    if not ticket:
        return jsonify({"error": "Not found"}), 404
    return ticket_schema.jsonify(ticket), 200

@service_tickets_bp.route('/ticket_id/assign-mechanic/<mechanic-id>', methods=['PUT'])
@cache.cached(timeout=60)
def assign_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    ticket.mechanic_id = mechanic_id
    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@service_tickets_bp.route('/ticket_id/remove-mechanic/<mechanic-id>', methods=['PUT'])
@cache.cached(timeout=60)
def remove_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    if ticket.mechanic_id != mechanic_id:
        return jsonify({"error": "This mechanic is not assigned to the ticket."}), 400

    ticket.mechanic_id = None
    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@service_tickets_bp.route("/<int:ticket_id>", methods=["PUT", "PATCH"])
def update_ticket(ticket_id):
    ticket = db.session.get(ServiceTicket, ticket_id)
    if not ticket:
        return jsonify({"error": "Not found"}), 404

    data = request.get_json() or {}
    try:
        ticket = ticket_schema.load(data, instance=ticket, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 400

    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@service_tickets_bp.route("/<int:ticket_id>", methods=["DELETE"])
@limiter.limit("30 per day")
def delete_ticket(ticket_id):
    ticket = db.session.get(ServiceTicket, ticket_id)
    if not ticket:
        return jsonify({"error": "Not found"}), 404
    db.session.delete(ticket)
    db.session.commit()
    return jsonify({"message": "deleted"}), 200
