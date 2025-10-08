from flask import Flask
from  blueprints.customers import customers_bp
from  blueprints.mechanics import mechanics_bp
from  blueprints.services_tickets import service_tickets_bp
from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_marshmallow import Marshmallow
from flask_sqlalchemy import SQLAlchemy



def create_app(config_name):
    cache = Cache()
    app = create_app('DevelopmentConfig')
    app = Flask(__name__)
    app.config.from_object(f'config.{config_name}')
    limiter = Limiter(
        get_remote_address,  
        app=app,
        default_limits=["200 per day", "50 per hour"],        
        storage_uri="memory://", 
    )
    ma = Marshmallow(app)

    with app.app_context():
        db.create_all()
        
    db = SQLAlchemy(app, model_class=Base)

    db.init_app(app)

    
    #intialize extensions
    ma.init_app(app)
    db.init_app(app)
    limiter.init_app(app)
    cache.init_app(app)

    
    
    #Register blueprints
    app.register_blueprint(customers_bp, url_prefix='/customers')
    app.register_blueprint(mechanics_bp, url_prefix='/mechanics')
    app.register_blueprint(service_tickets_bp, url_prefix='/service_tickets')
    app.register_blueprint(product_inventory_bp, url_prefix='/inventory')
    
    app.run()