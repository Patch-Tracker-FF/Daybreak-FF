from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

LATEST_CLIENT_BUILD = "OB9"
LATEST_REMOTE_CONFIG = "1.21.0"
MIN_SUPPORTED_BUILD = "OB9"

class VersionCheckRequest(BaseModel):
    client_build: str
    remote_config_version: str
    platform: str

@app.post("/v1/version-check")
def version_check(req: VersionCheckRequest):
    # Server apni source of truth se compare karta hai
    is_client_compatible = req.client_build == LATEST_CLIENT_BUILD
    needs_config_update = req.remote_config_version != LATEST_REMOTE_CONFIG

    if not is_client_compatible:
        return {
            "allowed": False,
            "reason": "CLIENT_OUTDATED",
            "required_build": LATEST_CLIENT_BUILD,
            "remote_config_version": LATEST_REMOTE_CONFIG,
        }

    return {
        "allowed": True,
        "reason": "OK",
        "client_build": LATEST_CLIENT_BUILD,
        "remote_config_version": LATEST_REMOTE_CONFIG,
        "sync_config_required": needs_config_update,
    }
