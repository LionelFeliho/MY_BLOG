# Lionel Feliho Personal Website Monorepo

## 1) Architecture Plan

- Frontend: Next.js (TypeScript, TailwindCSS) for all public pages.
- Backend: Django + DRF + Django Admin CMS + drf-spectacular OpenAPI docs.
- Data: PostgreSQL.
- Media: local filesystem in dev, S3 in production (`USE_S3=True`).
- Deploy: AWS App Runner from GitHub with automatic deploys on `main`.
- Domains:
  - `lionel-feliho.com` -> frontend
  - `api.lionel-feliho.com` -> backend

## 2) Repository Structure

```text
.
|-- backend/
|   |-- apps/content/
|   |   |-- migrations/
|   |   |-- admin.py
|   |   |-- filters.py
|   |   |-- models.py
|   |   |-- permissions.py
|   |   |-- schema_examples.py
|   |   |-- serializers.py
|   |   |-- urls.py
|   |   `-- views.py
|   |-- config/
|   |-- .env.example
|   |-- .env.local.example
|   |-- .env.prod.example
|   |-- Dockerfile
|   |-- entrypoint.sh
|   |-- apprunner.yaml
|   `-- requirements.txt
|-- frontend/
|   |-- app/
|   |-- components/
|   |-- lib/
|   |-- .env.example
|   |-- .env.local.example
|   |-- .env.prod.example
|   |-- Dockerfile
|   |-- apprunner.yaml
|   `-- package.json
|-- infra/
|   |-- apprunner/
|   |-- cloudfront/
|-- docker-compose.yml
|-- docker-compose.prod.yml
|-- launcher.ps1
`-- launcher.sh
```

## 3) API + Swagger

- Schema JSON: `/api/schema/`
- Swagger UI: `/api/docs/`
- Healthcheck: `/api/health/`

All CRUD operations for `Article`, `Project`, and `APIEntry` are annotated with `extend_schema` + `OpenApiExample`:
- List: query examples + paginated success/error examples
- Retrieve: path examples + detail success/error examples
- Create: multiple request examples + success/validation errors
- Update: multiple request examples + success/validation errors
- Delete: multiple path examples + delete success/error responses

Swagger UX is configured for clarity:
- operation IDs shown
- expanded operation lists
- request/response components split
- request duration visible

## 4) Local vs Prod Launcher

Switch between local development and production-like mode with one command.

### Windows PowerShell

```powershell
# Local dev mode
.\launcher.ps1 -Mode local -Action up -Build

# Production-like mode (gunicorn + next start)
.\launcher.ps1 -Mode prod -Action up -Build

# Logs / stop
.\launcher.ps1 -Mode prod -Action logs
.\launcher.ps1 -Mode prod -Action down
```

### Linux/macOS

```bash
chmod +x launcher.sh
./launcher.sh local up --build
./launcher.sh prod up --build
./launcher.sh prod logs
./launcher.sh prod down
```

Launcher behavior:
- Auto-prepares mode files on first run:
  - local mode -> `backend/.env.local`, `frontend/.env.local`
  - prod mode -> `backend/.env.prod`, `frontend/.env.prod`
- Activates selected mode by copying to `backend/.env` and `frontend/.env` automatically.
- Edit `*.env.local` and `*.env.prod` once, then switch modes safely without rewriting your settings.
- Uses compose files:
  - local -> `docker-compose.yml`
  - prod -> `docker-compose.yml` + `docker-compose.prod.yml`

## 4.1 VS Code F5 Debug (Local)

Files added:
- `.vscode/launch.json`
- `.vscode/tasks.json`
- `.vscode/settings.json`

How it works:
- Select launch profile: `Full Stack: Local Debug (F5)`.
- Press `F5`.
- Pre-launch task automatically:
  - prepares `backend/.env.local` and `frontend/.env.local` (if missing)
  - activates them to `backend/.env` and `frontend/.env`
  - starts PostgreSQL container only (`docker compose up -d postgres`)
- VS Code starts both:
  - Django debugger on `http://localhost:8000`
  - Next.js debugger on `http://localhost:3000`

Stop DB container when done:

```bash
docker compose stop postgres
```

If you get `django.db.utils.OperationalError` on `127.0.0.1:5432`:
- Start Docker Desktop first.
- Wait until Docker engine shows "running".
- Press `F5` again (pre-launch now verifies Docker and waits for PostgreSQL readiness).

## 5) Manual Local Run

```bash
cp backend/.env.local.example backend/.env
cp frontend/.env.local.example frontend/.env
docker compose up --build
```

Endpoints:
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000/api/`
- Swagger: `http://localhost:8000/api/docs/`
- Admin: `http://localhost:8000/admin/`
- Health: `http://localhost:8000/api/health/`

Create admin:

```bash
docker compose exec backend python manage.py createsuperuser
```

## 6) Exact AWS App Runner Deployment (GitHub + Auto Deploy)

This section is for public production deployment.

### 6.1 Prerequisites

- Route 53 hosted zone exists for `lionel-feliho.com`.
- GitHub repo contains this monorepo; deploy branch is `main`.
- RDS PostgreSQL available (recommended).

### 6.2 Create App Runner GitHub Connection

1. AWS Console -> **App Runner** -> **Create service**.
2. Source -> **Source code repository**.
3. Provider -> **GitHub**.
4. Click **Add new** connection.
5. In AWS Connector for GitHub OAuth flow:
   - choose GitHub account/org
   - grant repo access
6. Back in AWS, name connection (example: `github-main-connection`) and create.

You can reuse this connection for both backend and frontend services.

### 6.3 Create Backend App Runner Service (`api.lionel-feliho.com`)

1. App Runner -> **Create service**.
2. Repository provider: GitHub, select created connection.
3. Repository: your repo.
4. Branch: `main`.
5. Deployment trigger: **Automatic**.
6. Source directory: `backend`.
7. Runtime: Python 3.12.
8. Build command: `pip install -r requirements.txt`.
9. Start command: `./entrypoint.sh`.
10. Port: `8000`.
11. Health check path: `/api/health/`.
12. Set env vars/secrets:
    - `DEBUG=False`
    - `SECRET_KEY` (secret)
    - `DATABASE_URL` (secret)
    - `ALLOWED_HOSTS=api.lionel-feliho.com`
    - `CSRF_TRUSTED_ORIGINS=https://lionel-feliho.com,https://www.lionel-feliho.com`
    - `CORS_ALLOWED_ORIGINS=https://lionel-feliho.com,https://www.lionel-feliho.com`
    - `USE_S3=True`
    - `AWS_STORAGE_BUCKET_NAME`
    - `AWS_S3_REGION_NAME`
    - `AWS_ACCESS_KEY_ID` (secret)
    - `AWS_SECRET_ACCESS_KEY` (secret)
    - `LOG_LEVEL=INFO`
13. Create service.

### 6.4 Create Frontend App Runner Service (`lionel-feliho.com`)

1. App Runner -> **Create service**.
2. Same GitHub connection.
3. Repository + `main` branch.
4. Deployment trigger: **Automatic**.
5. Source directory: `frontend`.
6. Runtime: Node.js 20.
7. Build command: `npm ci && npm run build`.
8. Start command: `npm run start`.
9. Port: `3000`.
10. Env vars:
    - `NEXT_PUBLIC_API_BASE_URL=https://api.lionel-feliho.com/api`
    - `NEXT_PUBLIC_SITE_URL=https://lionel-feliho.com`
    - `NEXT_STATIC_EXPORT=false`
11. Health check path: `/`.
12. Create service.

### 6.5 Confirm Auto-Deploy

For each service:
1. Open App Runner service -> **Configuration** -> **Deployment**.
2. Ensure **Automatic deployments** is enabled.
3. Push a commit to `main`.
4. Verify deployment starts automatically in **Deployments** tab.

## 7) Route 53 + ACM + HTTPS Domain Attachment

App Runner custom domains use ACM certificates validated by DNS.

### 7.1 Attach `api.lionel-feliho.com` to backend service

1. Open backend App Runner service.
2. **Custom domains** -> **Associate domain**.
3. Enter `api.lionel-feliho.com`.
4. App Runner shows DNS records to create (target + ACM validation).
5. In Route 53 hosted zone `lionel-feliho.com`, create records exactly as shown.

Typical records:

| Record Name | Type | Value | Purpose |
|---|---|---|---|
| `api.lionel-feliho.com` | `CNAME` or `A (Alias)` | `<backend-service-id>.<region>.awsapprunner.com` | Traffic routing |
| `_xxxx.api.lionel-feliho.com` | `CNAME` | `_yyyy.acm-validations.aws.` | ACM DNS validation |

### 7.2 Attach `lionel-feliho.com` to frontend service

1. Open frontend App Runner service.
2. **Custom domains** -> **Associate domain**.
3. Enter `lionel-feliho.com`.
4. Add generated DNS records in Route 53.

Typical records:

| Record Name | Type | Value | Purpose |
|---|---|---|---|
| `lionel-feliho.com` | `A (Alias)` or provider-specific target | `<frontend-service-id>.<region>.awsapprunner.com` | Apex routing |
| `_xxxx.lionel-feliho.com` | `CNAME` | `_yyyy.acm-validations.aws.` | ACM DNS validation |

Optional:
- Add `www.lionel-feliho.com` as additional custom domain via App Runner API/CLI if needed, then route/redirect to apex.

### 7.3 Validation and go-live checks

1. Wait until both domains show **Active** in App Runner custom domains.
2. Verify:
   - `https://lionel-feliho.com` returns frontend
   - `https://api.lionel-feliho.com/api/health/` returns healthy JSON
3. Confirm SSL certificate chain in browser/security tab.

## 8) DNS/Certificate Troubleshooting

If domain status stays `Pending validation`:

1. Confirm records are in the **public** hosted zone (not private).
2. Verify record names are exact (no duplicated zone suffix).
3. Check CNAME values end with trailing dot in Route 53 (or equivalent valid absolute value).
4. Remove old/stale validation CNAMEs for the same name if conflicting.
5. Check DNS propagation:
   - `nslookup -type=CNAME _xxxx.api.lionel-feliho.com`
   - `nslookup api.lionel-feliho.com`
6. If using external DNS provider, disable proxy mode (must be DNS-only for validation).
7. Check CAA records allow Amazon trust issuers:
   - add/adjust CAA if certificate issuance is blocked.
8. Confirm App Runner service is healthy first; unhealthy service can block domain activation.
9. Re-run association (remove + re-add custom domain) if validation records changed.

## 9) Production Checklist

### Core env vars

- [ ] `DEBUG=False`
- [ ] strong `SECRET_KEY` stored as App Runner secret
- [ ] `DATABASE_URL` points to RDS/PostgreSQL
- [ ] `ALLOWED_HOSTS=api.lionel-feliho.com`
- [ ] `CSRF_TRUSTED_ORIGINS=https://lionel-feliho.com,https://www.lionel-feliho.com`
- [ ] `CORS_ALLOWED_ORIGINS=https://lionel-feliho.com,https://www.lionel-feliho.com`
- [ ] `LOG_LEVEL=INFO` (or `WARNING` in stricter mode)

### Static/media

- [ ] run `collectstatic` during deploy (already in entrypoint)
- [ ] `USE_S3=True` for persistent media uploads
- [ ] S3 bucket policy + IAM user scoped to media prefix
- [ ] lifecycle rules for old media versions (optional)

### App security

- [ ] HTTPS enforced (App Runner custom domains active)
- [ ] secure cookies + HSTS active in production
- [ ] only trusted users in Django `Admin`/`Editor` groups
- [ ] disable unused admin users and rotate passwords

### CORS/CSRF

- [ ] CORS only includes real frontend domains
- [ ] CSRF trusted origins include exact HTTPS domains
- [ ] no wildcard origins in production

### Healthchecks/observability

- [ ] health endpoint configured: `/api/health/`
- [ ] App Runner health check path set
- [ ] CloudWatch logs enabled and monitored
- [ ] alarms configured for 5xx/error spikes and unhealthy instances

### Deploy safety

- [ ] auto-deploy from `main` enabled
- [ ] run migrations at startup (`python manage.py migrate --noinput`)
- [ ] rollback plan documented (previous App Runner deployment)

### Backup strategy

- [ ] automated RDS backups enabled (daily + retention window)
- [ ] point-in-time recovery enabled for RDS
- [ ] periodic restore test in staging account
- [ ] media bucket versioning enabled
- [ ] export critical content snapshots periodically (articles/projects)

## 10) Data Models and CMS

- Article: `title`, `slug`, `hero_image`, `excerpt`, `body`, `tags`, `category`, `youtube_links`, `status`, `published_at`, `seo_title`, `seo_description`.
- Project: `name`, `slug`, `short_desc`, `long_desc`, `tech_stack`, `links`, `status`, `featured`, `images`.
- APIEntry: `name`, `subdomain_url`, `description`, `docs_url`, `github_url`, `status`.

Django Admin supports direct create/edit/publish for Articles and Projects, with image uploads and role-based permissions.

## 11) AWS Reference Docs

- App Runner source deployments: https://docs.aws.amazon.com/apprunner/latest/dg/manage-deploy.html
- App Runner GitHub connections: https://docs.aws.amazon.com/apprunner/latest/dg/manage-connections.html
- App Runner custom domains: https://docs.aws.amazon.com/apprunner/latest/dg/manage-custom-domains.html
- App Runner + Route 53 custom domain flow: https://docs.aws.amazon.com/apprunner/latest/dg/manage-custom-domains-route53.html
- ACM DNS validation: https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html
- App Runner health checks: https://docs.aws.amazon.com/apprunner/latest/dg/manage-configure-healthcheck.html
