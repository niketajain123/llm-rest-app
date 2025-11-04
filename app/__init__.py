from flask import Flask
from app.routes import api_blueprint
from app.config import Config
import logging #added
def create_app():
    app=Flask(__name__)
    app.config.from_object(Config)

    
# Configure logging
    logging.basicConfig(
        level=app.config.get("LOG_LEVEL", "INFO"),
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


    app.register_blueprint(api_blueprint)
    return app