"""Trim discovery documents and initialize the configured database at build time."""
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
from urllib.parse import urlsplit

packages = Path(sysconfig.get_paths()["purelib"])
documents = packages / "googleapiclient" / "discovery_cache" / "documents"
for document in documents.glob("*.json"):
    if document.name not in {"calendar.v3.json", "drive.v3.json"}:
        document.unlink()

# Never migrate SQLite or accidentally use production for a preview.
if os.environ.get("VERCEL_ENV") == "production":
    database_url = os.environ.get("DATABASE_URL_UNPOOLED") or os.environ.get("DATABASE_URL")
    if not database_url or urlsplit(database_url).scheme not in {"postgres", "postgresql"}:
        raise SystemExit("Production PostgreSQL DATABASE_URL is required.")
    target = urlsplit(database_url)
    allowed_hosts = {
        "ep-shiny-wave-avszmgon.c-11.us-east-1.aws.neon.tech",
        "ep-shiny-wave-avszmgon-pooler.c-11.us-east-1.aws.neon.tech",
    }
    if target.path != "/neondb" or target.hostname not in allowed_hosts:
        raise SystemExit("Unexpected production database target; migration stopped.")
    migration_env = dict(os.environ, DATABASE_URL=database_url)
    subprocess.run([sys.executable, "manage.py", "migrate", "--noinput"], env=migration_env, check=True)
