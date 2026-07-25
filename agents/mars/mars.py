from fastapi import FastAPI
import os

app = FastAPI(title="Mars Agent")

@app.get("/")
def root():
    return {"agent": "mars", "status": "online", "port": 8004}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
