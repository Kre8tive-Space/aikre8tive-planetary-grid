from fastapi import FastAPI
import os

app = FastAPI(title="Neptune Agent")

@app.get("/")
def root():
    return {"agent": "neptune", "status": "online", "port": 8008}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8008)
