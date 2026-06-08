import os
from flask import Flask, jsonify

# TODO Add Azure Application Insights SDK and configure Flask instramentation

def create_app():
    app = Flask(__name__)

    @app.route("/health")
    def health():
        # TODO: read ENVIRONMENT from os.environ
        # and include it in the response
        return jsonify({
            "status": "healthy",

        }), 200
    
    # TODO: import and register the movies blueprint here

    return app