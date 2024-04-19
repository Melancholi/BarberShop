import secrets as scr
class Config():
    SECRET_KEY=scr.token_hex(16)
    DEBUG=True
    TESTING= True
    FLASK_ENV= 'development'

class ConfigDev(Config):
    TESTING = False

class ConfigProd(Config):
    DEBUG = False
    TESTING = False
    FLASK_ENV = 'production'