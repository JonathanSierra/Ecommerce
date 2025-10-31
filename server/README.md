# Server (Python FastAPI backend)

This folder contains a minimal FastAPI backend using SQLite (good for local development). It is meant to live inside the same repository as your frontend.

Quick start (PowerShell):

```powershell
cd server
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
# copy environment example
copy .env.example .env
# run the server
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Endpoints:
- GET  /                -> health
- GET  /products/       -> list products
- POST /products/       -> create product (JSON body: name, description, price)

Notes:
- By default it uses SQLite (`./dev.db`). To use another database, set `DATABASE_URL` in `.env`.
- CORS is enabled for development (`allow_origins` is `*`). Restrict this for production.

MySQL (using MySQL Workbench)
--------------------------------

If you prefer to use a MySQL server (for example you manage it with MySQL Workbench), set `DATABASE_URL` in your `.env` to a MySQL URL. The format is:

```
mysql+pymysql://<username>:<password>@<host>:<port>/<database>
```

Example (local MySQL server):

```
DATABASE_URL=mysql+pymysql://myuser:mysecretpassword@127.0.0.1:3306/ecommerce_db
```

Notes and troubleshooting:
- Make sure your MySQL server is running and that the user has permission to create/select/update the `ecommerce_db` database.
- If the password contains special characters, url-encode them or avoid special characters in the password.
- To create the database from a MySQL client (Workbench SQL tab or CLI):

```sql
CREATE DATABASE IF NOT EXISTS ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

- Install dependencies (includes `pymysql` driver):

PowerShell:

```powershell
cd server
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
copy .env.example .env
# Edit .env and set DATABASE_URL to your MySQL URL
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Testing the API
- Health endpoint:

```powershell
curl http://127.0.0.1:8000/
```

- Create a product (POST JSON) — example using `curl`:

```powershell
curl -X POST "http://127.0.0.1:8000/products/" -H "Content-Type: application/json" -d '{"name":"Test","description":"desc","price":9.99}'
```

Frontend connection
- From your Vue frontend use the API base `http://127.0.0.1:8000` (or the host where the API runs).
- CORS is enabled for all origins during development. For production, set `allow_origins` in `main.py` to the frontend origin.
