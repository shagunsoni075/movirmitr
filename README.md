# moviemitr

A small Flask starter for an online movie ticket booking site. Server-rendered MVP with a clean lavender + white aesthetic.

## Quick start (dev)

1. Create a virtualenv and activate it (PowerShell):

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

2. Install deps:

   pip install -r requirements.txt

3. Run the app (choose one):

   - Dev server (quick, reloads):

     set FLASK_APP=run.py
     flask run

   - Production-like (recommended on Windows — no reloader):

     python scripts/serve_waitress.py

   - Alternate port (non-admin test):

     python -c "from app import create_app; app=create_app(); app.run(host='127.0.0.1', port=5001, debug=False)"

4. Seed sample data:

   python scripts/seed.py

> Note: If you see "refused to connect" in the browser, try opening http://127.0.0.1:5001 and/or run the static server to check loopback:

```powershell
# quick loopback test
python -m http.server 8000
curl -I http://127.0.0.1:8000
```

If loopback servers work but Flask is refused, consider adding a firewall rule or using a tunnel (ngrok/localtunnel). See the **Run & Network** section below.

## Project structure

- `app/` - Flask app package
- `templates/` - Jinja templates
- `static/css/style.css` - lavender theme
- `scripts/seed.py` - add sample movies and showtimes

## Stack & Run

**Backend:** Python 3.11, Flask, Flask-SQLAlchemy, Flask-Migrate, Flask-Login, Flask-WTF

**Database:** SQLite (default; configurable via `DATABASE_URL` env var)

**Frontend:** Jinja2 templates, vanilla JS (`static/js/seats.js`), Alpine.js (CDN), CSS in `static/css/style.css`

**Run options:**

- Development (auto-reload):

  ```powershell
  set FLASK_APP=run.py
  flask run
  ```

- Production-like (no reloader — uses Waitress on Windows):

  ```powershell
  python scripts/serve_waitress.py
  ```

- Quick non-admin port test:

  ```powershell
  python -c "from app import create_app; app=create_app(); app.run(host='127.0.0.1', port=5001, debug=False)"
  ```

**Tunneling (optional):** use `ngrok` or `localtunnel` to expose a public URL (ngrok requires an authtoken).

---

## Run & Network Troubleshooting

If your browser shows "refused to connect":

- Try the numeric loopback URL: `http://127.0.0.1:5000` or `http://127.0.0.1:5001` (avoid `localhost` IPv6 issues).
- Verify loopback works with a simple static server:

```powershell
python -m http.server 8000
curl -I http://127.0.0.1:8000
```

- If the static server works but Flask is refused, check Windows Firewall/antivirus or add a temporary inbound rule:

```powershell
# Run PowerShell as Administrator
New-NetFirewallRule -DisplayName "Allow Flask 5000" -Direction Inbound -LocalPort 5000 -Protocol TCP -Action Allow -Profile Any
```

- Alternatively, run on another port (5001) or use a tunnel.

---

**Tests:**

Run unit tests with `pytest` after installing test deps:

```powershell
pytest
```



## Next steps

- Authentication: email confirmation, password reset and role management (done: basic register/login and tests)
- Seat selection & booking: interactive seat map with availability and booking flow (in progress)
- Payments: integrate Stripe for secure payments (planned)
- Add Dockerfile and CI (optional)

## Testing

- Basic auth tests are included (`tests/test_auth.py`) and can be run with `pytest` (install developer deps first).

