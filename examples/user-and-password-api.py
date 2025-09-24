# Import libraries
from flask import Flask, jsonify, request
from flask_restful import Resource, Api
import json
import os

# Create the Flask app
app = Flask(__name__)

# Create an API object
api = Api(app)

# This decorator will require a username and password to be provided through the headers.
def authentication(func):
    def wrapper(*args, **kwargs):
        # Get the username and password from the request headers
        username = request.headers.get('username')
        password = request.headers.get('password')

        # Check if a username or password were not provided
        if username == None or password == None:
            return jsonify({'message': 'Invalid username or password.'})

        # Handle the case when a users.json file has not been created yet
        try:
            # Read the JSON data from the file
            with open(os.path.join('users', 'users.json'), 'r') as f:
                all_users = json.load(f)
        except:
            return jsonify({'message': 'No users have been created.'})

        # Check if there exists a username with the corresponding matching password
        if username in all_users:
            if all_users[username] == password:
                return func(*args, **kwargs)
            else:
                return jsonify({'message': 'Invalid username or password.'})
        else:
            return jsonify({'message': 'Invalid username or password.'})

    return wrapper

# Create create_user resource
class create_user(Resource):

    #########################################################################
    # Modify the PUT method to allow a username with a password to be created
    #########################################################################
    def put(self):
		
        # Retrieve the JSON from the PUT request
        data = request.json

        # Return a message
        return jsonify({'message': 'New user created.'})

    # Corresponds to GET method
    def get(self):

        # Handle the case when a users.json file has not been created yet
        try:
            # Read the JSON data from the file
            with open(os.path.join('users', 'users.json'), 'r') as f:
                all_users = json.load(f)
        except:
            return jsonify({'message': 'No users have been created.'})

        # Return the JSON data
        return jsonify(all_users)

# Create Hello resource
class Hello(Resource):

    @authentication
    def get(self):

        return jsonify({'message': 'Hello World!'})

# Add the defined resources along with their corresponding urls
api.add_resource(create_user, '/user')
api.add_resource(Hello, '/')

# Driver function
if __name__ == '__main__':

	app.run(debug = True)