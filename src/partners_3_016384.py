import yaml


def load_partners_3(path="config/partners.yml"):
    """Read config/partners.yml of the core repository. Keys and values must match that file."""
    with open(path) as f:
        data = yaml.safe_load(f)
    return {"name": data["partner_name"], "token": data["partner_token"]}
