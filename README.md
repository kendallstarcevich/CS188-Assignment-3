# NBA Player Stats API
## Kendall Starcevich - CS188 Assignment #3

This project is a simple Flask-RESTful API that serves as a wrapper for the public [NBA Statistics Go API](https://documenter.getpostman.com/view/25652688/2sB34Zs4xZ). It provides endpoints to fetch total player statistics for a given season and team, and demonstrates handling for both GET and POST requests, input validation, and custom error messages.

## Part 6: Buggy and Revert Commit Information

* **Buggy Commit SHA:** 5b5c778
* **Revert Commit SHA:** 008b5b6

## API Documentation

### Hello class
#### 1. Welcome Message

A simple endpoint to confirm the API is running. Gives instructions on how to make requests.

* **Endpoint:** `/`
* **Method:** `GET`
* **Description:** Returns a welcome message and instructions about making a request.
* **Example Request:**: http://127.0.0.1:5000/ (no arguments necessary)

### TeamStats class
#### 2. Fetch Team Stats

This is the main endpoint for fetching player statistics. It supports both `GET` and `POST` methods.

* **Endpoint:** `/teamstats`

**Parameters:**

| Parameter  | Type    | Required | Description                                                  |
|------------|---------|----------|--------------------------------------------------------------|
| `season`   | integer | **Yes** | The season year (e.g., `2025`).                                |
| `team`     | string  | **Yes** | The three-letter team abbreviation (e.g., `HOU`, `LAL`).       |
| `pageSize` | integer | No       | The number of player results to return. Defaults to 20.      |

A full list of the 3-letter team abbreviations can be found here: [NBA Team Abbreviations](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_National_Basketball_Association/National_Basketball_Association_team_abbreviations)

If a season or team that does not exist is requested (or there is a typo), an error saying this will be thrown. There are also errors thrown if any of the parameters are the wrong type, or if the required 'season' and 'team' paramaters are missing.


**Example Requests:**

 - **`GET`**: this will return 5 players' stats from the LA Lakers 2025 season.
 
        http://127.0.0.1:5000/teamstats?season=2025&team=LAL&pageSize=5

 - **`POST`**: *Because this API cannot be written to, `POST` does the same thing as `GET`, but sent as a JSON in Postman. The paramaters are the same for both.* this will return 5 player's stats from the LA Lakers 2025 season.
    
        {
            "season": 2025,
            "team": "LAL",
            "pageSize": 5
        }

**Results**

Format of the result for the requests above:
```json 
{
  "data": [
    {
      "age": 40,
      "assists": 575,
      "blocks": 39,
      "defensiveRb": 474,
      "effectFgPercent": 0.571,
      "fieldAttempts": 1270,
      "fieldGoals": 651,
      "fieldPercent": 0.513,
      "ft": 259,
      "ftAttempts": 331,
      "ftPercent": 0.782,
      "games": 70,
      "gamesStarted": 70,
      "isPlayoff": false,
      "minutesPg": 2444,
      "offensiveRb": 72,
      "personalFouls": 99,
      "playerId": "jamesle01",
      "playerName": "LeBron James",
      "points": 1710,
      "position": "SF",
      "season": 2025,
      "steals": 70,
      "team": "LAL",
      "threeAttempts": 396,
      "threeFg": 149,
      "threePercent": 0.376,
      "totalRb": 546,
      "turnovers": 260,
      "twoAttempts": 874,
      "twoFg": 502,
      "twoPercent": 0.574
    },
    {
      "age": 26,
      "assists": 421,
      "blocks": 22,
      "defensiveRb": 268,
      "effectFgPercent": 0.556,
      "fieldAttempts": 1037,
      "fieldGoals": 477,
      "fieldPercent": 0.46,
      "ft": 321,
      "ftAttempts": 366,
      "ftPercent": 0.877,
      "games": 73,
      "gamesStarted": 73,
      "isPlayoff": false,
      "minutesPg": 2550,
      "offensiveRb": 61,
      "personalFouls": 151,
      "playerId": "reaveau01",
      "playerName": "Austin Reaves",
      "points": 1475,
      "position": "SG",
      "season": 2025,
      "steals": 81,
      "team": "LAL",
      "threeAttempts": 531,
      "threeFg": 200,
      "threePercent": 0.377,
      "totalRb": 329,
      "turnovers": 177,
      "twoAttempts": 506,
      "twoFg": 277,
      "twoPercent": 0.547
    },
    {
      "age": 31,
      "assists": 141,
      "blocks": 90,
      "defensiveRb": 380,
      "effectFgPercent": 0.546,
      "fieldAttempts": 758,
      "fieldGoals": 400,
      "fieldPercent": 0.528,
      "ft": 253,
      "ftAttempts": 321,
      "ftPercent": 0.788,
      "games": 42,
      "gamesStarted": 42,
      "isPlayoff": false,
      "minutesPg": 1440,
      "offensiveRb": 119,
      "personalFouls": 82,
      "playerId": "davisan02",
      "playerName": "Anthony Davis",
      "points": 1081,
      "position": "C",
      "season": 2025,
      "steals": 54,
      "team": "LAL",
      "threeAttempts": 94,
      "threeFg": 28,
      "threePercent": 0.298,
      "totalRb": 499,
      "turnovers": 93,
      "twoAttempts": 664,
      "twoFg": 372,
      "twoPercent": 0.56
    },
    {
      "age": 25,
      "assists": 211,
      "blocks": 12,
      "defensiveRb": 202,
      "effectFgPercent": 0.53,
      "fieldAttempts": 559,
      "fieldGoals": 245,
      "fieldPercent": 0.438,
      "ft": 197,
      "ftAttempts": 249,
      "ftPercent": 0.791,
      "games": 28,
      "gamesStarted": 28,
      "isPlayoff": false,
      "minutesPg": 984,
      "offensiveRb": 24,
      "personalFouls": 68,
      "playerId": "doncilu01",
      "playerName": "Luka Don\u010di\u0107",
      "points": 789,
      "position": "PG",
      "season": 2025,
      "steals": 45,
      "team": "LAL",
      "threeAttempts": 269,
      "threeFg": 102,
      "threePercent": 0.379,
      "totalRb": 226,
      "turnovers": 104,
      "twoAttempts": 290,
      "twoFg": 143,
      "twoPercent": 0.493
    },
    {
      "age": 26,
      "assists": 83,
      "blocks": 26,
      "defensiveRb": 216,
      "effectFgPercent": 0.597,
      "fieldAttempts": 576,
      "fieldGoals": 293,
      "fieldPercent": 0.509,
      "ft": 87,
      "ftAttempts": 113,
      "ftPercent": 0.77,
      "games": 59,
      "gamesStarted": 57,
      "isPlayoff": false,
      "minutesPg": 1869,
      "offensiveRb": 79,
      "personalFouls": 105,
      "playerId": "hachiru01",
      "playerName": "Rui Hachimura",
      "points": 775,
      "position": "PF",
      "season": 2025,
      "steals": 45,
      "team": "LAL",
      "threeAttempts": 247,
      "threeFg": 102,
      "threePercent": 0.413,
      "totalRb": 295,
      "turnovers": 49,
      "twoAttempts": 329,
      "twoFg": 191,
      "twoPercent": 0.581
    }
  ],
  "pagination": {
    "page": 1,
    "pageSize": 5,
    "pages": 8,
    "total": 38
  }
}
``` 

These results are stored in .json files in the responses folder. Each time there is a new request, the contents of these two .json files are rewwritten to have the most recent request data. 
- `GET` requests are stored in get_response.json 
- `POST` requests are stored in post_response.json