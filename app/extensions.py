cache = Cache()
limiter = Limiter(get_remote_address, default_limits=["200 per day", "50 per hour"], storage_uri="memory://")
ma = Marshmallow()
db = SQLAlchemy()
