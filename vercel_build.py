"""Keep only the Google discovery documents needed by Horilla in the deployment."""
from pathlib import Path
import sysconfig

packages = Path(sysconfig.get_paths()["purelib"])
documents = packages / "googleapiclient" / "discovery_cache" / "documents"
for document in documents.glob("*.json"):
    if document.name not in {"calendar.v3.json", "drive.v3.json"}:
        document.unlink()
