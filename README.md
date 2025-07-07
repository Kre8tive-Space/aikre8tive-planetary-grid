# AiKre8tive-
Ai for Real Creators 
# AiKre8tive Planetary Agent Grid

## Overview

The AiKre8tive Planetary Agent Grid is a fully autonomous, modular, reasoning DevOps and NLP planetary swarm. It orchestrates 25 specialized FastAPI-based microservices, each running independently on designated ports, forming an intelligent, self-healing, secure distributed system. The platform is designed for multi-cloud, edge, or Termux-based deployment with pm2 orchestration, supporting real-time mission operations.

---

## Core Features

- 25 planetary microservices, each with a specialized role
- Fully asynchronous FastAPI endpoints
- Integrated Groq API support (LLaMA models)
- Local fallback using transformers (LLaMA 2)
- Snowflake connector for structured/unstructured data pipelines
- Coral Studio heartbeat monitoring
- Fetch AI Agentverse registration
- PM2-based process control
- Secure .env-based credential handling
- Ready for Netlify static frontend dashboard
- Discord mission control channel integration (via webhooks)

---

## Planetary Agents

| Planet     | Function                             | Port   |
|------------|--------------------------------------|--------|
| Mercury    | Session Manager                      | 8001   |
| Venus      | NLP Prompt Router                    | 8002   |
| Earth      | Data Cleaner                         | 8003   |
| Mars       | Vectorizer                           | 8004   |
| Jupiter    | Hyperparameter Tuner                 | 8005   |
| Saturn     | Vector Store                         | 8006   |
| Uranus     | A2A Broker                           | 8007   |
| Neptune    | Snowflake Ingest & Transform         | 8008   |
| Pluto      | Retry Queue                          | 8009   |
| Ceres      | Performance Metrics                  | 8010   |
| Pallas     | Sentiment Analysis                   | 8011   |
| Hygiea     | Responsible AI / Bias Auditor        | 8012   |
| Vesta      | Token Manager                        | 8013   |
| Eris       | Threat Detection                     | 8014   |
| Haumea     | Summarizer                           | 8015   |
| Makemake   | Model Retraining Trigger             | 8016   |
| Sedna      | Compliance Logger                    | 8017   |
| Quaoar     | Scaling Strategy Manager             | 8018   |
| Orcus      | QA Harness                           | 8019   |
| Ixion      | DevOps Finalizer                     | 8020   |
| Varuna     | API Documentation                    | 8021   |
| Triton     | Streaming Adapter                    | 8022   |
| Titania    | UI Health Check                      | 8023   |
| Oberon     | Audit Recorder                       | 8024   |
| Ariel      | Reporting & Visualization            | 8025   |

---

## Deployment

1. Clone this repo:
    ```bash
    git clone https://github.com/TheKre8tive/aikre8tive-planetary-grid.git
    ```
2. Change into the directory:
    ```bash
    cd aikre8tive-planetary-grid
    ```
3. Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Install PM2:
    ```bash
    npm install -g pm2
    ```
5. Start the planetary grid:
    ```bash
    pm2 start ecosystem.config.js
    ```
6. To keep pm2 alive:
    ```bash
    pm2 startup
    pm2 save
    ```

For Termux:
```bash
chmod +x scripts/termux-deploy.sh
./scripts/termux-deploy.sh
