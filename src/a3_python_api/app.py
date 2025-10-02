#import libraries
from flask import Flask, jsonify, request
from flask_restful import reqparse, Api, Resource
import requests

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
        return jsonify(response.json())
    
    def post(self):
       
       """
       Handles POST requests to fetch total player stats from the NBA API.
       Expects a JSON body with 'season' (year) and 'team' (abbreviation).
       """

       data = request.json
       season = data['season']
       team = data['team']
       page_size = data.get('pageSize', 20) #Gemini suggested using .get() to provide a default value

       post_response = requests.get(EXTERNAL_API_URL, params={'season': season, 'team': team, 'pageSize': page_size})
       return jsonify(post_response.json())


# add the resource to API and define endpoint URL
api.add_resource(Hello, '/')
api.add_resource(TeamStats, '/teamstats')

# driver
if __name__ == '__main__':
    app.run(debug=True)