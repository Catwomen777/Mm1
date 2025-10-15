class Config:
    SECRET_KEY = set('SECRET_KEY')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    TESTING = False


class DevelopmentConfig(Config):
   SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
   DEBUG = True
   
class TestingConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    TESTING = True
    DEBUG = True
class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = ('DATABASE_URL', 'sqlite:///prod.db')
    DEBUG = False
    TESTING = False
    

