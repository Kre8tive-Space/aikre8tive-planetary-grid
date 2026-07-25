from fastapi import FastAPI
import uvicorn

app = FastAPI(title="AiKre8tive Unified Planetary Grid", version="2.0")

# The 26 Planetary Agents mapped to their designated ports and tracks
AGENTS = {
    "mercury": {"port": 8001, "track": "General"},
    "venus": {"port": 8002, "track": "Qualcomm NLP"},
    "earth": {"port": 8003, "track": "Data"},
    "mars": {"port": 8004, "track": "Vector"},
    "jupiter": {"port": 8005, "track": "Hyperparameter"},
    "saturn": {"port": 8006, "track": "Vector Store"},
    "uranus": {"port": 8007, "track": "Agent Broker"},
    "neptune": {"port": 8008, "track": "Snowflake"},
    "pluto": {"port": 8009, "track": "Retry"},
    "ceres": {"port": 8010, "track": "Performance Metrics"},
    "pallas": {"port": 8011, "track": "Sentiment"},
    "hygiea": {"port": 8012, "track": "Bias Audit"},
    "vesta": {"port": 8013, "track": "Token"},
    "eris": {"port": 8014, "track": "Threat Detection"},
    "haumea": {"port": 8015, "track": "Summarizer"},
    "makemake": {"port": 8016, "track": "Retraining"},
    "sedna": {"port": 8017, "track": "Compliance"},
    "quaoar": {"port": 8018, "track": "Scaling"},
    "orcus": {"port": 8019, "track": "QA"},
    "ixion": {"port": 8020, "track": "DevOps Finalizer"},
    "varuna": {"port": 8021, "track": "API Docs"},
    "triton": {"port": 8022, "track": "Streaming"},
    "titania": {"port": 8023, "track": "UI Health"},
    "oberon": {"port": 8024, "track": "Audit Recorder"},
    "ariel": {"port": 8025, "track": "Reporting"},
    "alfai": {"port": 8026, "track": "Core Orchestrator"}
}

@app.get("/")
def root():
    return {"status": "online", "grid": "AiKre8tive Unified Planetary Grid", "agents": len(AGENTS)}

@app.get("/health")
def health():
    return {"status": "healthy", "memory_optimized": True}

# Dynamically generate endpoints for all 26 agents
for agent_name, meta in AGENTS.items():
    def create_endpoint(name=agent_name, m=meta):
        @app.get(f"/{name}")
        def get_agent():
            return {"agent": name, "status": "online", "port": m["port"], "track": m["track"]}
    create_endpoint()

if __name__ == "__main__":
    # Run on port 8000 as the unified gateway
    uvicorn.run(app, host="0.0.0.0", port=8000)
