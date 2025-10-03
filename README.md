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

 - **GET**: this will return 20 players' stats from the LA Lakers 2025 season.
 
        http://127.0.0.1:5000/teamstats?season=2025&team=LAL

 - **POST**: *Because this API cannot be written to, POST does the same thing as GET, but sent as a JSON in Postman. The paramaters are the same* this will return 5 player's stats from the LA Lakers 2025 season.
    
        {
            "season": 2025,
            "team": "LAL",
            "pageSize": 5
        }