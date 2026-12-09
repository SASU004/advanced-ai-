from datetime import datetime
from fastmcp import FastMCP

mcp=FastMCP("Utility Server")
#name of the mcp server 

@mcp.tool()
def get_time():
    """Return the current date and time as a formatted string """   #writing this is necessary cause the decorator needs this as mcp description
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


mcp.run(show_banner=False)