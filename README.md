## Address Book API (FastAPI)

Minimal address book API built with **FastAPI**, using **SQLite** for
persistence. Addresses include postal details and geographic coordinates,
and can be queried within a given distance of a location.

### Requirements

- **Python**: 3.9 or later
- (Optional but recommended) A virtual environment

### Setup

From the project root:

1. **Create and activate a virtual environment (Windows / PowerShell)**

   ```bash
   python -m venv venv
   (For Linux)
   source .\venv\bin\activate
   
   (For Windows)
   .\venv\Scripts\activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

From the project root, with the virtual environment activated:

```bash
uvicorn app.main:app --reload
```

The application will start (by default on `http://127.0.0.1:8000`).

- Interactive API docs (Swagger UI): `http://127.0.0.1:8000/docs`
- Alternative docs (ReDoc): `http://127.0.0.1:8000/redoc`

### Main Endpoints

- **Health check**
  - `GET /health`

- **Addresses**
  - `POST /addresses/` – Create an address
  - `GET /addresses/{address_id}` – Get a single address
  - `GET /addresses/` – List addresses (`skip`, `limit` for pagination)
  - `PATCH /addresses/{address_id}` – Partially update an address
  - `DELETE /addresses/{address_id}` – Delete an address
  - `GET /addresses/within-radius` – Addresses within a radius
    - Query params:
      - `lat` (float, -90 to 90)
      - `lon` (float, -180 to 180)
      - `radius_km` (float, > 0)

### Example Usage (via `curl`)

Create an address:

```bash
curl -X POST "http://127.0.0.1:8000/addresses/" ^
  -H "Content-Type: application/json" ^
  -d "{\"label\": \"Home\", \"street\": \"123 Main St\", \"city\": \"Manila\", \"country\": \"Philippines\", \"postal_code\": \"1000\", \"latitude\": 14.5995, \"longitude\": 120.9842}"
```

List addresses:

```bash
curl "http://127.0.0.1:8000/addresses/?skip=0&limit=10"
```

Find addresses within 5 km of given coordinates:

```bash
curl "http://127.0.0.1:8000/addresses/within-radius?lat=14.5995&lon=120.9842&radius_km=5"
```

