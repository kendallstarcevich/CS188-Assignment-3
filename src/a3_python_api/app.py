#import libraries
from flask import Flask, jsonify, request
from flask_restful import reqparse, Api, Resource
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
    def get(self):
        return {'message': 'Welcome to the NBA Playgit switch feature/part1er Stats API! Use the /teamstats endpoint with season and team parameters to fetch player stats.'}
    

class TeamStats(Resource):
    def get(self):
        """
        Handles GET requests to fetch total player stats from the NBA API.
        Requires 'season' (year) and 'team' (abbreviation) as query parameters.
        Optionally accepts 'pageSize' (number of players returned, default is 20).
        """
        parser = reqparse.RequestParser() #Gemini introduced me to reqparse
        
        parser.add_argument('season', type=int, required=True, help='Season year (e.g., 2025) cannot be blank!', location='args')
        parser.add_argument('team', type=str, required=True, help='Team abbreviation (e.g., HOU) cannot be blank!', location='args')
        parser.add_argument('pageSize', type=int, location='args') #optional
        args = parser.parse_args()

        response = requests.get(EXTERNAL_API_URL, params=args)            
        data = response.json() 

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
        """
        data = request.json
        season = data['season']
        team = data['team']
        page_size = data.get('pageSize', 20) #Gemini suggested using .get() to provide a default value

        response = requests.get(EXTERNAL_API_URL, params={'season': season, 'team': team, 'pageSize': page_size})
        data = response.json()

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