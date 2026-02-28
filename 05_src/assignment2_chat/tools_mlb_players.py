from langchain.tools import tool
import json
import requests
# from utils.logger import get_logger

# _logs = get_logger(__name__)

@tool
def get_mlb_player(name:str) -> str:
    """
    An API call to a mlb player database service is made.
    The API call is to https://statsapi.mlb.com/api/v1/people/search
    and takes the players first and last name as a parameter. 
    It seems not every player is in the database so it just returns not found
    if the player requested is not in the database.


    """
    # _logs.debug(f'Getting information for player: {name}')
    response = get_player_info_from_service(name)
    info = get_details_from_response(name, response)
    # _logs.debug(f'Player info result: {info}')
    print(f"\n⚾ TOOL CALLED: get_mlb_player({name})\n")
    return info




def get_player_info_from_service(name: str):
    url = "https://statsapi.mlb.com/api/v1/people/search"
    
    params = {
        "sportId": 1,   # 1 = MLB
        "name": name
    }

    response = requests.get(url, params=params)
 
    return response.json()



def get_details_from_response(name: str, response_json: dict) -> str:
    people = response_json.get("people", [])
    
    if not people:
        return f"No player found for {name}."
    
    # Look for exact full name match
    player = next((p for p in people if p.get("fullName", "").lower() == name.lower()), None)

    if not player:
        return f"No player found for {name}."

    height = player.get("height", "Height not found")
    weight = player.get("weight", "Weight not found")
    birth_country = player.get("birthCountry", "Birth country not found")
    
    position = player.get("primaryPosition", {}).get("name", "Position not found")
    team = player.get("currentTeam", {}).get("name", "Team not found")

    info = (
        f"{player.get('fullName', name)} is {height}, "
        f"{weight} lbs from {birth_country}. "
        f"He is a(n) {position}."
    )
    
    return info

