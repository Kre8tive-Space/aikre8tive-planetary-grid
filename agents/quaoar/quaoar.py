from fastapi import FastAPI
import os

app = FastAPI(title="Quaoar Agent")

@app.get("/")
def root():
    return {"agent": "quaoar", "status": "online", "port": 8018}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8018)
