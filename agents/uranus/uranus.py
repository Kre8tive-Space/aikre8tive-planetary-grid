from fastapi import FastAPI
import os

app = FastAPI(title="Uranus Agent")

@app.get("/")
def root():
    return {"agent": "uranus", "status": "online", "port": 8007}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8007)
