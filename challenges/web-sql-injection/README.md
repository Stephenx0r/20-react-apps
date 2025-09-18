## Web - Baby SQLi

Service (when running): `http://localhost:8080/sqli/`

Endpoints:
- `/users?search=...` vulnerable to SQL injection via string interpolation
- `/login?username=...&password=...` also vulnerable

Target: Extract the flag stored in the database table `flags(flag)`.

Hint: UNION SELECT can help exfiltrate from another table.

Run locally without Docker:

1. `FLAG=FLAG{baby_sqli_basics} python3 challenge/app.py`
2. Visit `http://127.0.0.1:5000/`

Run via Docker (requires docker + compose):

```
docker compose up --build
```

Then browse `http://localhost:8080/sqli/`.
