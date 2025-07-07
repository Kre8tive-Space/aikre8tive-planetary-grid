from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
async def index():
    return {"agent": "mercury", "status": "online"}

@app.post("/interactions")
async def interactions(request: Request):
    data = await request.json()
    if data.get("type") == 1:
        return {"type": 1}
    return {
        "type": 4,
        "data": {"content": "Mercury agent received your message."}
    }
