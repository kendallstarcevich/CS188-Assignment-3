# Import libraries
from flask import Flask, jsonify
from flask_restful import Resource, Api, request

# Create the Flask app
app = Flask(__name__)

# Create an API object
api = Api(app)

# This decorator will require an API key to be provided through the header.
def require_api_key(func):
    def wrapper(*args, **kwargs):
        api_key = request.headers.get('api-key')

        if api_key == 'password123':
            return func(*args, **kwargs)
        else:
            return jsonify({'message': 'Invalid API key.'})

    return wrapper

# Create Hello resource
class Hello(Resource):

    # Use the "require_api_key" decorator to require an API key when the GET method is used.
    @require_api_key
    def get(self):

        return jsonify({'message': 'Hello World!'})

# Add the defined resources along with their corresponding urls
api.add_resource(Hello, '/')

# Driver function
if __name__ == '__main__':

	app.run(debug = True)