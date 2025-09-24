# Import libraries
from flask import Flask, jsonify, request
from flask_restful import Resource, Api
import requests

# Create the Flask app
app = Flask(__name__)

# Create an API object
api = Api(app)

# Create API resource
class API(Resource):

    # Corresponds to the GET request. This function is called whenever there is a GET request for this resource.
    def get(self):
        
        # API from https://eonet.gsfc.nasa.gov/docs/v2.1#eventsAPI
        r = requests.get('https://eonet.gsfc.nasa.gov/api/v2.1/events?days=20', auth=('user', 'pass'))

        return jsonify(r.json())
	
    # Corresponds to the POST request.
    def post(self):
        
        # Retrieve the JSON from the POST request
        data = request.json
        
        # Get coordinates from POST request
        lat = data['latitude']
        lon = data['longitude']
        
        # Use an f-string to use the data from the POST request in the external API call
		# API from https://www.weather.gov/documentation/services-web-api
        forecast = requests.get(f'https://api.weather.gov/gridpoints/GID/{lat},{lon}/forecast/hourly', auth=('user', 'pass'))
        
        return jsonify(forecast.json())

# Add the defined resources along with their corresponding urls
api.add_resource(API, '/api')

# Driver function
if __name__ == '__main__':

	app.run(debug = True)