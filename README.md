# physical-ai-systems

End-to-end **Physical AI & Robotics Data Infrastructure** implementations bridging Lakehouse engineering principles with multimodal sensor ingestion, temporal synchronization, semantic edge-case mining, and synthetic simulation pipelines.

> **Background & Goal:** Built as part of my transition from 4.5+ years of production data engineering (Python, SQL, PySpark) into Physical AI & Embodied Robotics data systems while pursuing my Master of Information and Data Science (MIDS) at UC Berkeley.

---

## Modules

| Directory | Domain | Core Focus | Status |
| :--- | :--- | :--- | :--- |
| `01-rerun-multimodal-viz/` | Spatial Telemetry & Debugging | Synchronized 3D point-cloud, RGB camera, and joint time-series logging with `rerun-sdk` | **Completed** |
| `02-mcap-sensor-sync/` | Multimodal ETL & Ingestion | Parsing raw ROS 2 `.mcap` logs and aligning asynchronous sensor streams (30Hz–200Hz) into validated Parquet / Hugging Face LeRobot format | Planned (Jan 10) |
| `03-ray-delta-lakehouse/` | Distributed Processing & Versioning | Parallel multi-episode ingestion with Ray Data and ACID dataset versioning/time-travel via Delta Lake / DuckDB | Planned (Jan 14) |
| `04-lancedb-edge-case-miner/` | Data Engine & Failure Mining | CLIP multimodal embeddings + SQL telemetry filters in LanceDB to query and visualize rare robot failure modes | Planned (Jan 17) |
| `05-mujoco-sim-pipeline/` | Synthetic Data & Statistical QA | Headless MuJoCo trajectory generation paired with automated statistical drift gates (KS-test / Wasserstein distance) | Planned (Jan 22) |

---

## Toolchain & Stack
* **Languages & Core Data:** Python 3.11+, SQL, Polars, PyArrow, Apache Parquet, DuckDB
* **Robotics & Spatial Formats:** `rerun-sdk`, MCAP (ROS 2), Hugging Face LeRobot, MuJoCo
* **Distributed & Multimodal Storage:** Ray Data, Delta Lake, LanceDB, `open_clip`
* **Dev & Orchestration:** `uv`, Docker / Docker Compose, GitHub Actions

---

## Quickstart

```bash
# Clone the repository
git clone https://github.com/<your-username>/physical-ai-systems.git
cd physical-ai-systems
```
