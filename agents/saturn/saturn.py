from fastapi import FastAPI
import os

app = FastAPI(title="Saturn Agent")

@app.get("/")
def root():
    return {"agent": "saturn", "status": "online", "port": 8006}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8006)
