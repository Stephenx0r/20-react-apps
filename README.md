# ByteQuest CTF

Repo for building and running CTF challenges locally. Includes example Web and Crypto challenges.

- challenges/: individual challenge folders
- infra/: shared infrastructure (nginx, db, scripts)
- ctf.json: registry and flag format config

Run without Docker (Web SQLi only):

```
FLAG=FLAG{baby_sqli_basics} python3 challenges/web-sql-injection/challenge/app.py
```

Run with Docker (if available):

```
docker compose up --build
```

Then visit `http://localhost:8080/sqli/`.

Challenges included:

- Web: `challenges/web-sql-injection` (baby SQL injection)
- Crypto: `challenges/crypto-xor` (repeating-key XOR)
