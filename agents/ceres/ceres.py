from fastapi import FastAPI
import os

app = FastAPI(title="Ceres Agent")

@app.get("/")
def root():
    return {"agent": "ceres", "status": "online", "port": 8010}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8010)
