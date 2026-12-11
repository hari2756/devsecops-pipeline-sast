import os

class Config:
    # REMEDIATED: Secrets loaded dynamically from environment variables
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", os.urandom(24).hex())
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    
    # REMEDIATED: Debug mode disabled by default
    DEBUG = False
    DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///enterprise_users.db")