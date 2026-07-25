from fastapi import FastAPI
import os

app = FastAPI(title="Hygiea Agent")

@app.get("/")
def root():
    return {"agent": "hygiea", "status": "online", "port": 8012}

@app.get("/health")
def health():
    return {"status": "healthy", "track": os.getenv("TRACK", "General")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8012)
