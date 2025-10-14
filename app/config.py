class DevelopmentConfig:
   SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
   DEBUG = True
   
   class TestingConfig(DevelopmentConfig):
       pass
   
   class ProductionConfig(DevelopmentConfig):
       pass
