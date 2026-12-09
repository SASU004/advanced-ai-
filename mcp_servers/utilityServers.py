from datetime import datetime
from fastmcp import FastMCP
import requests 

mcp=FastMCP("Weather Server")
#name of the mcp server 

@mcp.tool()
def get_city_weather(city):
    """Returns the current weather for a given city"""
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status() #this will raise HTTPError if somehting is wrong 
    return response.text


mcp.run(show_banner=False)