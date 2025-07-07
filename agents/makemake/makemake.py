from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
async def index():
    return {"agent": "makemake", "status": "online"}

@app.post("/interactions")
async def interactions(request: Request):
    data = await request.json()
    if data.get("type") == 1:
        return {"type": 1}
    return {
        "type": 4,
        "data": {"content": "Makemake agent received your message."}
    }
