#import libraries
from flask import Flask, jsonify
from flask_restful import reqparse, Api, Resource #the purpose of reqparse is to parse the arguments from the request, Gemini showed me this
import requests
import json
import os

#create the flask app
app = Flask(__name__)

#create the API object
api = Api(app)

# The URL for the external NBA Player Totals API
EXTERNAL_API_URL = 'https://api.server.nbaapi.com/api/playertotals'

class Hello(Resource):
    """
    A simple resource to test the API is running and give basic usage instructions.
    """
    def get(self):
        return {'message': 'Welcome to the NBA Stats API! Use the /teamstats endpoint with season and team parameters to fetch player stats. There is also an optional argument for pageSize which denotes how many players to return. For example, to get 5 players from the 2025 Lakers, you would call: /teamstats?season=2025&team=LAL&pageSize=5'}
    

class TeamStats(Resource):
    def get(self):
        """
        Handles GET requests to fetch total player stats from the NBA API.
        Requires 'season' (year) and 'team' (abbreviation) as query parameters.
        Optionally accepts 'pageSize' (number of players returned, default is 20).
        """
        parser = reqparse.RequestParser() #Gemini introduced me to reqparse and 'help'
        
        parser.add_argument('season', type=int, required=True, help='Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!', location='args')
        parser.add_argument('team', type=str, required=True, help='Team cannot be blank, and must be a valid abbreviation (ex: HOU for Houston Rockets)!', location='args')
        parser.add_argument('pageSize', type=int, help='The number of players to return must be an int greater than 0 (ex: 5)', location='args') #optional
        args = parser.parse_args()

        response = requests.get(EXTERNAL_API_URL, params=args)            
        data = response.json()

        if not data.get('data'): #Gemini helped me add this error handling, throws 404 if there is no data found from request
                return {'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'}, 404

        # Create a directory named "responses" if it doesn't exist
        if not os.path.exists('responses'):
            os.makedirs('responses')

        # Save the data to get_response.json
        file_path = os.path.join('responses', 'get_response.json')
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4) # indent=4 makes the file readable

        return jsonify(data)
    
    def post(self):
        """
        Handles POST requests to fetch total player stats from the NBA API.
        Expects a JSON body with 'season' (year) and 'team' (abbreviation).
        Optionally accepts 'pageSize' (number of players returned, default is 20).
        """
        parser = reqparse.RequestParser() #Gemini introduced me to reqparse and 'help'
        parser.add_argument('season', type=int, required=True, help='Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!', location='json')
        parser.add_argument('team', type=str, required=True, help='Team cannot be blank, and must be a valid abbreviation (ex: HOU for Houston Rockets)!', location='json')
        parser.add_argument('pageSize', type=int, help='The number of players to return must be an int greater than 0 (ex: 5)', location='json') #optional
        args = parser.parse_args()

        response = requests.get(EXTERNAL_API_URL, params=args)       
        data = response.json()

        if not data.get('data'): #throws 404 if there is no data found from request
                return {'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'}, 404
        
        # Create a directory named "responses" if it doesn't exist
        if not os.path.exists('responses'):
            os.makedirs('responses')
            
        # Save the data to post_response.json
        file_path = os.path.join('responses', 'post_response.json')
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        return jsonify(data)

# add the resource to API and define endpoint URL
api.add_resource(Hello, '/')
api.add_resource(TeamStats, '/teamstats')

# driver
if __name__ == '__main__':
    app.run(debug=True)