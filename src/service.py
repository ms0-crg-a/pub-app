import os

# Service tagging for deployments.
SERVICE_TAG = os.environ.get("SERVICE_TAG", "pub-app-default")


def service_tag() -> str:
    """Return the deployment SERVICE_TAG, normalised."""
    tag = SERVICE_TAG.strip().lower()
    if not tag:
        tag = "pub-app-default"
    return tag


def set_service_tag(value: str) -> None:
    global SERVICE_TAG
    SERVICE_TAG = value
