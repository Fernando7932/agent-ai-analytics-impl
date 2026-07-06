import os
from google.adk.cli.fast_api import get_fast_api_app
import uvicorn
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()


AGENT_DIR = os.path.dirname(os.path.abspath(__file__))
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")

if not GOOGLE_CLOUD_PROJECT:
    raise ValueError(
        "GOOGLE_CLOUD_PROJECT no esta configurado. "
        "Configura la variable de entorno en deployment/env.yaml"
    )


app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    allow_origins=["*"],
    web=False,
    trace_to_cloud=True,
    auto_create_session=True,
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)