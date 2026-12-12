# Dreambright HR demo

This checkout uses Horilla HR 2.0. The login reads the company name from Horilla's
white-label settings and shows Dreambright before company setup. Horilla telemetry
is disabled in this checkout.

## Local preview

Start the official development stack with `docker compose up --build -d` and open
<http://localhost:8000>. Initialize a new database with the development setup
password in `docker-compose.yml` and create a company named **Dreambright**. Use
fictional employees and records. The upstream demo fixtures are also available for
local exploration.

## Vercel preview

Import this repository as a Django project. Use a dedicated PostgreSQL database
for the demo and set these environment variables on the preview:

| Variable | Value |
| --- | --- |
| `DATABASE_URL` | Dedicated PostgreSQL connection string with TLS |
| `DEBUG` | `False` |
| `HORILLA_ENV` | `production` |
| `SECRET_KEY` | A unique, randomly generated secret |
| `DB_INIT_PASSWORD` | A separate, randomly generated setup password |
| `ALLOWED_HOSTS` | The exact preview hostname |
| `CSRF_TRUSTED_ORIGINS` | The corresponding HTTPS origin |

Apply `python manage.py migrate --noinput` once from an environment with the same
settings and access to the demo database. Initialize the Dreambright company and
create the first administrator from the protected preview. Verify login and the
employee, attendance and leave screens before sharing the URL.

This configuration targets interactive HR screens. File uploads require
persistent storage, and scheduled jobs require a separate scheduler process.
Vercel will collect and serve Django's static files during the build. Validate the
Python function bundle size in the first Vercel build.

See the [Horilla source](https://github.com/horilla/horilla-hr) and the
[Vercel Django guide](https://vercel.com/docs/frameworks/full-stack/django).
