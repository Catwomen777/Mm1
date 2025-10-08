from .extensions import ma
from .models import Service_tickets


class Service_ticketsSchemas(ma.SQLALchemyAutoSchema):
    class Meta:
        model = Service_tickets
        load_instance = True
        
service_ticket_schema = Service_ticketSchema()
service_ticket_schema = Service_ticketSchema(many=True)