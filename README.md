# 3R Backend — RGB Pixel CSV Validation, API & Reconstruction (`practice1`)

A reproducible Python package, CLI tool, and FastAPI backend for validating flat RGB pixel CSV datasets, computing per-channel statistics, and reconstructing 2D images—paired with a decoupled Streamlit frontend (`jjyellow/3r-frontend`).

## 1. Team & Evidence Navigation Links

| Item | Link / Value |
| :--- | :--- |
| **Member Name & GitHub** | 黃鈺翔  / `@jjyellow` |
| **Backend Repository** | https://github.com/JJyellow/3R--.git |
| **Frontend Repository** |  https://github.com/JJyellow/3R-frontend.git (Tag: `v1.0.0`) |
| **Backend Docker Hub** | https://hub.docker.com/r/jjyellow/practice1 (`jjyellow/practice1:0.2.0`) |
| **Frontend Docker Hub** |  https://hub.docker.com/r/jjyellow/3r-frontend (`jjyellow/3r-frontend:1.0.0`) |
| **Demonstrated Commit SHA** | 30698886c0f185e71bec4c8aebf59df98d680600 |
| **GitHub Actions CI Run** | https://github.com/JJyellow/3R--/actions/runs/47886182651 |
| **Pull Requests & History** | https://github.com/JJyellow/3R--/pulls?q=is%3Apr+state%3Aclosed |

## 2. Dataset, Question & Declared Processing Behavior

* **Real Use Case**: Embedded systems and LED matrix developers frequently store small icons or sprite graphics as flat RGB CSV tables before flashing them onto microcontrollers or OLED displays. This tool lets developers validate channel boundaries and preview the exact 2D pixel layout in a browser to catch dimension typos or transposed rows before hardware deployment.
* **Dataset & Licence**: Synthetic public dataset `data/heart_16x16.csv` (256 rows × 3 columns: `r`, `g`, `b`), generated specifically for this project under the **MIT Licence** (contains no personal, private, or sensitive data).
* **Question**: What does the underlying 2D image look like when reconstructed from a flat RGB pixel CSV table of a given `(width, height)`, and what are its average red, green, and blue intensities?
* **Declared Processing Behavior**:
  * **Input**: A UTF-8 CSV file with exact columns `r, g, b`, plus positive integers `width` and `height`.
  * **Validation Rules**: Rejects missing/NaN values (missing is never treated as `0`), non-integer or out-of-range RGB values (`< 0` or `> 255`), and row-count mismatches (`len(rows) != width * height`), returning `ValueError` in CLI/package and HTTP `422` in the API.
  * **Output**: Exact validated RGB pixel array reshaped to `(height, width, 3)` and per-channel arithmetic means (`R: 239.41`, `G: 154.80`, `B: 168.16` on `heart_16x16.csv`).

---

## 3. Setup, Execution & Compose Communication

### A. Isolated Local Environment & Tests
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
pytest
```

### B. Run Tagged Release Image via CLI (`docker run -v`)

```bash
docker pull jjyellow/practice1:0.2.0
docker run --rm -v "$(pwd)/data:/data" jjyellow/practice1:0.2.0 practice1 /data/heart_16x16.csv --width 16 --height 16
```

### C. Full-Stack Startup (`docker compose up --build`)

```bash
docker compose up --build
```

* **Host Browser UI**: Open `http://127.0.0.1:8501`
* **Service Communication**: Compose creates an isolated internal bridge network. The `frontend` container sends HTTP `POST` requests to `BACKEND_URL=http://backend:8080` (using Docker's internal service DNS rather than `localhost`, which inside the frontend container refers to itself) after the `backend` container passes its `/health` check.
* **Configuration Hygiene**: Secrets and local virtual environments (`.env`, `.venv`) are excluded via `.gitignore`; `.env.example` documents non-secret defaults.

---

## 4. Explicit Agreement Rules (Documented in `tests/`)

* **Exact Match**: Pixel counts, dimensions, column names, integer RGB values, row ordering, and validation error rejections must match identically across runs.
* **Null Handling**: Missing/empty cells (`NaN`) are strictly preserved as invalid nulls and rejected—never coerced to `0`.
* **Derived Decimal Tolerance**: Only derived floating-point channel means allow numerical tolerance `abs(actual - expected) <= max(1e-9, 1e-9 * abs(expected))` against the first run as reference; raw pixel values have zero tolerance.

---

## 5. 3R Verification Captures & Logs

* **Environment**: `Python 3.12` inside `.venv` vs. `python:3.12-slim` in `jjyellow/practice1:0.2.0`
* **Input Identity**: `data/heart_16x16.csv` (`sha256sum`: 3a231e21212639e000b4ec68317a27fecc183551c3fdc8aed91fcad882fd44b4  data/heart_16x16.csv)

### A. Repeatability (Same Local Environment, Two Runs)

```bash
practice1 data/heart_16x16.csv --width 16 --height 16 > run1.txt
practice1 data/heart_16x16.csv --width 16 --height 16 > run2.txt
diff -s run1.txt run2.txt

```

**Captured Outcome**:

```text
Files run1.txt and run2.txt are identical

```

### B. Replicability (Local Run vs. Docker Hub Release Container)

```bash
docker run --rm -v "$(pwd)/data:/data" jjyellow/practice1:0.2.0 practice1 /data/heart_16x16.csv --width 16 --height 16 > docker_run.txt
diff -s run1.txt docker_run.txt

```

**Captured Outcome**:

```text
Files run1.txt and docker_run.txt are identical

```

---

## 6. Repository Workflow & Pull Requests

* All feature additions, bug fixes, and documentation updates were developed on dedicated branches (`feat/*`, `fix/*`, `docs/*`) and merged into `main` via Pull Requests after passing GitHub Actions CI checks:
* **Pull Request History**: https://github.com/JJyellow/3R--/pulls?q=is%3Apr
* **Commit History**: https://github.com/JJyellow/3R--/commits/main

