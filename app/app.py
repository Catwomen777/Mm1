from flask import Flask
from blueprints.customers import customers_bp
from blueprints.mechanics import mechanics_bp
from blueprints.servicetickets import service_tickets_bp
from blueprints.inventory import product_inventory_bp
from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_marshmallow import Marshmallow
from flask_sqlalchemy import SQLAlchemy


cache = Cache()
limiter = Limiter(get_remote_address, default_limits=["200 per day", "50 per hour"], storage_uri="memory://")
ma = Marshmallow()
db = SQLAlchemy()




def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(f'config.{config_name}')
    
    cache.init_app(app)
    limiter.init_app(app)
    ma.init_app(app)
    db.init_app(app)

   

    with app.app_context():
        db.create_all()

    
    
    app.register_blueprint(customers_bp, url_prefix='/customers')
    app.register_blueprint(mechanics_bp, url_prefix='/mechanics')
    app.register_blueprint(service_tickets_bp, url_prefix='/service_tickets')
    app.register_blueprint(inventory_bp, url_prefix='/inventory')
    
    return app
if __name__ == '__main__':
    app = create_app('DevelopmentConfig')
    app.run()