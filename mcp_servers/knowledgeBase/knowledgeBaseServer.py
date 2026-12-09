from datetime import datetime
from fastmcp import FastMCP
import requests 

from rag import search
import logging

logger= logging.getLogger(__name__)

mcp=FastMCP("Knowledge Base Server")
#name of the mcp server 

@mcp.tool()
def search_knowledge_base(query):
    """Searches the Zorvex Technologies company knowledge base: leave, medical, HR, hiring, tech, incident """
    results = search(query, top_k=2)

    logger.info(f" 📚 Knowledge Base search: {query}")

    blocks = []
    for r in results:
        logger.info(f"  {r['score']:.2f} - {r['source']} #{r['chunk_id']}")
        blocks.append(f"[{r['source']} #{r['chunk_id']}]\n{r['text']}")

    return "\n\n".join(blocks)

mcp.run(show_banner=False)