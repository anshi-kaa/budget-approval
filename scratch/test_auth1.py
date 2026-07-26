import asyncio
from app.main import auth1
from app.database import SessionLocal
from starlette.requests import Request

async def test():
    session = {
        "user": {
            "id": 2,
            "name": "Naveen Bansal",
            "email": "anshikasing@test.com",
            "role": "AUTH1"
        }
    }
    
    scope = {
        "type": "http",
        "method": "GET",
        "path": "/auth1",
        "headers": [],
        "session": session,
        "query_string": b""
    }
    req = Request(scope)
    
    db = SessionLocal()
    response = await auth1(request=req, db=db)
    
    # We must render the response to get the body
    body = response.body.decode("utf-8")
    
    import re
    # Extract tab-pending div content
    match = re.search(r'(<div class="tabpanel" id="tab-pending">.*?</div>\s*<!-- FULL REGISTER TAB -->)', body, re.DOTALL)
    if match:
        print("--- Rendered tab-pending Panel ---")
        print(match.group(1))
    else:
        print("tab-pending not found in rendered HTML")

if __name__ == "__main__":
    asyncio.run(test())
