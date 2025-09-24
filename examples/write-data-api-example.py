# Import libraries
from flask import Flask, jsonify, request
from flask_restful import Resource, Api
import json
import os

# Create the Flask app
app = Flask(__name__)

# Create an API object
api = Api(app)

# Create Data resource
class Data(Resource):

    # Corresponds to PUT method
    def put(self):
		
        # Retrieve the JSON from the PUT request
        data = request.json

        # Create "data" directory if it doesn't already exist
        if not os.path.exists('data'):
            os.makedirs('data')
        
        # Write the JSON data to a file called "data.json"
        with open(os.path.join('data', 'data.json'), 'w') as f:
            json.dump(data, f)
		
        # Return a message
        return jsonify({'message': 'Data written.'})

    # Corresponds to GET method
    def get(self):

        # Read the JSON data from the file
        with open(os.path.join('data', 'data.json'), 'r') as f:
            data = json.load(f)

        # Return the JSON data
        return jsonify(data)

# Add the defined resources along with their corresponding urls
api.add_resource(Data, '/data')

# Driver function
if __name__ == '__main__':

	app.run(debug = True)