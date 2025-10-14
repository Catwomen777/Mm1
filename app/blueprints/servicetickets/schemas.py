from ...utils.extensions import ma
from app.blueprints.servicetickets.models import Service_tickets



class Service_ticketsSchema(ma.SQLALchemyAutoSchema):
    class Meta:
        model = Service_tickets
        load_instance = True
        
service_ticket_schema = Service_ticketSchema()
service_ticket_schema = Service_ticketSchema(many=True)