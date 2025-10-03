import pytest
from a3_python_api.app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client


#--------------------------------------- 'GET' METHOD TESTS ------------------------------------------
def test_hello_get(client):
    """
    Test the root endpoint to ensure it returns the welcome message.
    """
    response = client.get('/')
    assert response.status_code == 200
    assert response.json == {"message": 'Welcome to the NBA Stats API! Use the /teamstats endpoint with season and team parameters to fetch player stats. There is also an optional argument for pageSize which denotes how many players to return. For example, to get 5 players from the 2025 Lakers, you would call: /teamstats?season=2025&team=LAL&pageSize=5'}


def test_response_get(client):
    """
    this is the 'smoke test', it verifies the endpoint returns the expected data, but may fail over time if the API is updated
    """
    response = client.get('/teamstats?season=2025&team=LAL&pageSize=1')
    assert response.status_code == 200
    assert response.json == {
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
                "isPlayoff": False,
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
            }
        ],
        "pagination": {
            "page": 1,
            "pageSize": 1,
            "pages": 38,
            "total": 38
        }
    }


def test_blank_season_get(client):
    """
    Test missing required 'season' parameter.
    """
    response = client.get('/teamstats?team=OKC&pageSize=5')
    assert response.status_code == 400
    assert response.json == {
    "message": {
        "season": "Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!"
    }
}
    
def test_string_season_get(client):
    """
    Test invalid 'season' parameter (string instead of integer).
    """
    response = client.get('/teamstats?team=OKC&season=twentytwenty&pageSize=5')
    assert response.status_code == 400
    assert response.json == {
    "message": {
        "season": "Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!"
    }
}
    
def test_invalid_season_get(client):
    """
    Test valid type for a season that should return no data.
    """
    response = client.get('/teamstats?team=OKC&season=2050&pageSize=5')
    assert response.status_code == 404
    assert response.json == {
    'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'
}
    

def test_blank_team_get(client):
    """
    Test missing required 'team' parameter.
    """
    response = client.get('/teamstats?season=2025&pageSize=5')
    assert response.status_code == 400
    assert response.json == {
    "message": {
        "team": "Team cannot be blank, and must be a valid abbreviation (ex: HOU for Houston Rockets)!"
    }
}
    
def test_invalid_team_get(client):
    """
    Test valid type for a team that should return no data.
    """
    response = client.get('/teamstats?team=Lakers&season=2020&pageSize=5')
    assert response.status_code == 404
    assert response.json == {
    'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'
}
    
    
def test_string_pageSize_get(client):
    """
    Test invalid 'pageSize' parameter (string instead of integer).
    """
    response = client.get('/teamstats?team=OKC&season=2020&pageSize=five')
    assert response.status_code == 400
    assert response.json == {
    "message": {
        "pageSize": "The number of players to return must be an int greater than 0 (ex: 5)"
    }
}

#----------------------------------- 'POST' METHOD TESTS, used Gemini for 'payload' --------------------------------------
def test_response_post(client):
    """
    POST smoke test: Verifies the endpoint returns the expected data
    for a known query (LAL, 2025 season) sent via a JSON body.
    """
    payload = {
        "season": 2025,
        "team": "LAL",
        "pageSize": 1
    }
    response = client.post('/teamstats', json=payload)
    
    # The expected response is the same as the GET request
    assert response.status_code == 200
    assert response.json == {
        "data": [
            {
                "age": 40, "assists": 575, "blocks": 39, "defensiveRb": 474,
                "effectFgPercent": 0.571, "fieldAttempts": 1270, "fieldGoals": 651,
                "fieldPercent": 0.513, "ft": 259, "ftAttempts": 331, "ftPercent": 0.782,
                "games": 70, "gamesStarted": 70, "isPlayoff": False, "minutesPg": 2444,
                "offensiveRb": 72, "personalFouls": 99, "playerId": "jamesle01",
                "playerName": "LeBron James", "points": 1710, "position": "SF",
                "season": 2025, "steals": 70, "team": "LAL", "threeAttempts": 396,
                "threeFg": 149, "threePercent": 0.376, "totalRb": 546, "turnovers": 260,
                "twoAttempts": 874, "twoFg": 502, "twoPercent": 0.574
            }
        ],
        "pagination": {
            "page": 1, "pageSize": 1, "pages": 38, "total": 38
        }
    }


def test_blank_season_post(client):
    """
    POST Test: Missing required 'season' parameter in the JSON body.
    """
    payload = {
        "team": "OKC",
        "pageSize": 5
    }
    response = client.post('/teamstats', json=payload)
    
    assert response.status_code == 400
    assert response.json == {
        "message": {
            "season": "Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!"
        }
    }

def test_string_season_post(client):
    """
    POST Test: 'season' parameter has the wrong data type (string) in the JSON body.
    """
    payload = {
        "team": "OKC",
        "season": "twentytwenty",
        "pageSize": 5
    }
    response = client.post('/teamstats', json=payload)

    assert response.status_code == 400
    assert response.json == {
        "message": {
            "season": "Season cannot be blank, and it must be a valid year in integer form (ex: 2020)!"
        }
    }

def test_invalid_season_post(client):
    """
    POST Test: Valid request for a season that should return no data.
    """
    payload = {
        "team": "OKC",
        "season": 2050,
        "pageSize": 5
    }
    response = client.post('/teamstats', json=payload)
    
    assert response.status_code == 404
    assert response.json == {
        'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'
    }

def test_blank_team_post(client):
    """
    POST Test: Missing required 'team' parameter in the JSON body.
    """
    payload = {
        "season": 2025,
        "pageSize": 5
    }
    response = client.post('/teamstats', json=payload)
    
    assert response.status_code == 400
    assert response.json == {
        "message": {
            "team": "Team cannot be blank, and must be a valid abbreviation (ex: HOU for Houston Rockets)!"
        }
    }

def test_invalid_team_post(client):
    """
    POST Test: Valid request for a team that should return no data.
    """
    payload = {
        "team": "Lakers",
        "season": 2020,
        "pageSize": 5
    }
    response = client.post('/teamstats', json=payload)
    
    assert response.status_code == 404
    assert response.json == {
        'message': 'No player statistics found for the specified season and team. Verify that the season is a valid year and the team is a valid abbreviation.'
    }
    
def test_string_pageSize_post(client):
    """
    POST Test: 'pageSize' parameter has the wrong data type (string) in the JSON body.
    """
    payload = {
        "team": "OKC",
        "season": 2020,
        "pageSize": "five"
    }
    response = client.post('/teamstats', json=payload)
    
    assert response.status_code == 400
    assert response.json == {
        "message": {
            "pageSize": "The number of players to return must be an int greater than 0 (ex: 5)"
        }
    }