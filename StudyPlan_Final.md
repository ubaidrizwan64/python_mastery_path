# Program: **Python Mastery**

**Grand Total: 525 learning hours** (self‑paced)

---

## Module 1 — Python Core Foundations (60 h)

**Goal:** rock‑solid Python fundamentals and small end‑user scripts.

### Chapter 1.1 — Setup & REPL (3 h)

- Topics & Concepts: Python installers (python.org, Anaconda), `pyenv`, `venv`, `conda`; PATH; REPL usage; running `.py` scripts.
- Techniques: create/activate env, pip install, pipx, simple shebang, virtualenv best practices.

### Chapter 1.2 — Basic Types & Ops (7 h)

- Topics & Concepts: `int`, `float`, `str`, `bool`, `NoneType`, casting, numeric precision.
- Techniques: arithmetic, floor div, modulo, exponent, string concatenation, formatting.

### Chapter 1.3 — Strings & Text (6 h)

- Topics & Concepts: indexing, slicing, immutability, `.split()`, `.join()`, `.format()`, f-strings, encoding/decoding, common methods.
- Techniques: parsing, regex basics, unicode handling.

### Chapter 1.4 — Collections I — Lists & Tuples (8 h)

- Topics & Concepts: list ops, mutability, list methods, tuple immutability, packing/unpacking.
- Techniques: list comprehensions, nested lists, shallow vs deep copy.

### Chapter 1.5 — Collections II — Dicts & Sets (8 h)

- Topics & Concepts: dict CRUD, `.get()`, `.items()`, set operations, hashing, use‑cases.
- Techniques: dict & set comprehensions, ordered dict behavior, performance considerations.

### Chapter 1.6 — Control Flow (6 h)

- Topics & Concepts: `if/elif/else`, ternary, `for`, `while`, `range()`, `enumerate()`, `zip()`.
- Techniques: loop patterns, early exit, nested loops, comprehensions for concise transformation.

### Chapter 1.7 — Functions & Modules (8 h)

- Topics & Concepts: `def`, return values, positional/keyword args, default args, docstrings, `__name__ == "__main__"`.
- Techniques: `*args`, `**kwargs`, basic module creation, importing, stable API design.

### Chapter 1.8 — File I/O & Context Managers (6 h)

- Topics & Concepts: `open()`, modes (`r`, `w`, `a`, `b`), `with` statement, CSV/JSON basics.
- Techniques: safe reading/writing, `csv` & `json` modules, error handling around I/O.

### Chapter 1.9 — Small Projects & Exercises (8 h)

- Topics & Concepts: integrate previous topics.
- Deliverables: CLI utilities (e.g., CSV summarizer), small automation scripts, unit tests for utility functions.

---

## Module 2 — Intermediate Python (75 h)

**Goal:** professional, modular code and idiomatic Python.

### Chapter 2.1 — OOP Foundations (12 h)

- Topics & Concepts: classes, instances, attributes, methods, `__init__`, `self`.
- Techniques: encapsulation, instance vs class variables, simple class design.

### Chapter 2.2 — Advanced OOP & Design (10 h)

- Topics & Concepts: inheritance, composition, `super()`, mixins, magic methods (`__str__`, `__repr__`, `__len__`, `__iter__`).
- Techniques: dataclasses, `abc` abstract base classes, SOLID principles in Python.

### Chapter 2.3 — Functional Tools & Higher Order (6 h)

- Topics & Concepts: `map`, `filter`, `reduce`, `lambda`, `functools` (`partial`, `lru_cache`).
- Techniques: pure functions, immutability patterns, small functional pipelines.

### Chapter 2.4 — Iterators & Generators (8 h)

- Topics & Concepts: iterator protocol, `__iter__`, `__next__`, `yield`, generator expressions.
- Techniques: streaming large data, memory‑efficient pipelines.

### Chapter 2.5 — Decorators & Context Managers (6 h)

- Topics & Concepts: function decorators, `functools.wraps`, class decorators, `contextlib.contextmanager`, `__enter__/__exit__`.
- Techniques: timing/logging decorators, resource management patterns.

### Chapter 2.6 — Standard Library Deep Dive (6 h)

- Topics & Concepts: `collections` (deque, Counter, defaultdict, namedtuple), `itertools`, `pathlib`, `datetime`.
- Techniques: choose right DS, iterator tools, path manipulation.

### Chapter 2.7 — Testing & Quality (8 h)

- Topics & Concepts: `unittest`, `pytest`, assertions, fixtures, test doubles (mocks).
- Techniques: write tests first, basic CI test workflow, coverage basics.

### Chapter 2.8 — Packaging, Tools & Workflow (7 h)

- Topics & Concepts: `setup.cfg`, `pyproject.toml`, `pip`, `venv`, pre-commit hooks, linters (ruff), formatter (black).
- Techniques: create package, publish to private index, dependency pinning.

### Chapter 2.9 — Intermediate Project (12 h)

- Deliverable: modular CLI app or reusable library with tests, packaging, basic CI.

---

## Module 3 — Data Handling & Analysis (85 h)

**Goal:** professional data ingestion, cleaning, transformation and EDA.

### Chapter 3.1 — NumPy (12 h)

- Topics & Concepts: ndarray, broadcasting, vectorized ops, memory layout.
- Techniques: array creation, slicing, masking, performance tips.

### Chapter 3.2 — Pandas — Core (20 h)

- Topics & Concepts: Series/DataFrame, indexing, `.loc`/`.iloc`, groupby, merge/join, missing data handling.
- Techniques: read/write CSV/Excel/SQL, chainable transformations, pipeline patterns.

### Chapter 3.3 — Data Cleaning & Feature Engineering (10 h)

- Topics & Concepts: outliers, null imputation, type conversion, datetimes, categorical encoding.
- Techniques: consistent data types, mapping, one-hot / ordinal encoding, scaling.

### Chapter 3.4 — Exploratory Data Analysis (12 h)

- Topics & Concepts: summary stats, distributions, cross-tabs, correlation.
- Techniques: pivot tables, multi-index, EDA checklists.

### Chapter 3.5 — Time Series & Advanced Grouping (10 h)

- Topics & Concepts: datetime index, resampling, rolling windows, lead/lag.
- Techniques: seasonal decomposition, time‑aware splits.

### Chapter 3.6 — Data Engineering Basics (8 h)

- Topics & Concepts: CSV/Parquet differences, chunked reading, streaming ETL basics.
- Techniques: efficient IO, memory optimization, parquet & feather usage.

### Chapter 3.7 — Data Analysis Mini-Project (13 h)

- Deliverable: AdventureWorks EDA notebook, cleaned dataset export, short findings report, visuals.

---

## Module 4 — Data Visualization & Reporting (40 h)

**Goal:** produce clear, reproducible visual analyses and automated reports.

### Chapter 4.1 — Matplotlib Core (8 h)

- Topics & Concepts: figure/axes, plotting types, labels, legends, styles.
- Techniques: subplots, saving high‑quality images.

### Chapter 4.2 — Seaborn & Statistical Plots (8 h)

- Topics & Concepts: distribution plots, categorical plots, regression plots, heatmaps.
- Techniques: aesthetic defaults, annotation, statistical storytelling.

### Chapter 4.3 — Interactive Viz (Plotly / Altair) (8 h)

- Topics & Concepts: interactivity, hover, selection, dashboards basics.
- Techniques: export interactive HTML, embed in notebooks.

### Chapter 4.4 — Reporting & Dashboards (8 h)

- Topics & Concepts: Streamlit basics, Jupyter dashboards, export to Excel/PDF.
- Techniques: automated report generation, scheduled report scripts.

### Chapter 4.5 — Visualization Project (8 h)

- Deliverable: multi-sheet report, interactive dashboard snippet, charts saved under `output/charts`.

---

## Module 5 — Machine Learning Foundations (110 h)

**Goal:** full supervised/unsupervised ML lifecycle and basic deep learning.

### Chapter 5.1 — Statistics & ML Math Foundations (15 h)

- Topics & Concepts: descriptive statistics, probability distributions, hypothesis testing, covariance, bias/variance tradeoff.
- Techniques: significance testing, effect size, confidence intervals.

### Chapter 5.2 — Scikit‑learn Essentials (20 h)

- Topics & Concepts: estimators API, transforms, `Pipeline`, scaling, encoding.
- Techniques: train/test split, cross‑validation, grid/random search.

### Chapter 5.3 — Supervised Models (25 h)

- Topics & Concepts: linear regression, logistic regression, decision trees, random forest, gradient boosting (XGBoost/LightGBM).
- Techniques: feature importance, regularization, ensembling.

### Chapter 5.4 — Unsupervised Models (12 h)

- Topics & Concepts: clustering (k‑means, DBSCAN), dimensionality reduction (PCA, t‑SNE, UMAP).
- Techniques: silhouette, elbow method, preprocessing for clustering.

### Chapter 5.5 — Model Evaluation & MLOps Basics (12 h)

- Topics & Concepts: metrics for regression/classification, confusion matrix, ROC/AUC, calibration.
- Techniques: model persistence (joblib), model monitoring basics.

### Chapter 5.6 — Intro to Deep Learning (18 h)

- Topics & Concepts: NN basics, activation functions, loss, backprop, overfitting/regularization.
- Frameworks: Keras/TensorFlow or PyTorch basics.
- Techniques: simple feedforward nets, training loops, callbacks.

### Chapter 5.7 — ML Mini‑Projects (8 h)

- Deliverables: one supervised pipeline + one unsupervised analysis (both reproducible & exportable).

---

## Module 6 — Automation, Scripting & Web (65 h)

**Goal:** automate work, fetch and process web data, build reliable scripts.

### Chapter 6.1 — Scripting & Automation (15 h)

- Topics & Concepts: `argparse`/`click`, cron/windows scheduler, subprocess, file ops automation.
- Techniques: robust CLI apps, logging & retries, idempotent scripts.

### Chapter 6.2 — Web Scraping & APIs (18 h)

- Topics & Concepts: `requests`, response handling, RESTful APIs, JSON, rate limiting.
- Techniques: `BeautifulSoup`, scraping dynamic sites, polite scraping, pagination, session reuse.

### Chapter 6.3 — Browser Automation (8 h)

- Topics & Concepts: Selenium/Playwright basics, headless browsers, interacting with JS.
- Techniques: selectors, waits, CAPTCHAs awareness, scraping dynamic content.

### Chapter 6.4 — Integration & Notification (8 h)

- Topics & Concepts: sending emails, Slack/Teams webhooks, file exports, scheduled pipelines.
- Techniques: generate and send report attachments, idempotent runs.

### Chapter 6.5 — Automation Projects (16 h)

- Deliverable: scheduled ETL job that reads input, cleans data, updates report, and notifies stakeholders.

---

## Module 7 — Software Engineering, DevOps & Deployment (70 h)

**Goal:** productionize Python code and ML models.

### Chapter 7.1 — Version Control & Collaboration (8 h)

- Topics & Concepts: Git branching strategies, PRs, code review etiquette.
- Techniques: rebasing vs merging, resolving conflicts.

### Chapter 7.2 — CI/CD & Testing Pipelines (10 h)

- Topics & Concepts: GitHub Actions / GitLab CI basics, unit/integration tests, test matrices.
- Techniques: automate tests, linting, build badges.

### Chapter 7.3 — Containerization (15 h)

- Topics & Concepts: Dockerfile patterns, multi‑stage builds, images & registries.
- Techniques: docker-compose, environment variables, secrets basics.

### Chapter 7.4 — App Serving & APIs (12 h)

- Topics & Concepts: Flask / FastAPI fundamentals, API design, serialization.
- Techniques: build simple model‑serving endpoints, health checks, basic auth.

### Chapter 7.5 — Monitoring, Logging & Observability (8 h)

- Topics & Concepts: structured logging, Prometheus basics, log aggregation.
- Techniques: instrument app, basic dashboards & alerts.

### Chapter 7.6 — Deployment Patterns & Cloud Basics (7 h)

- Topics & Concepts: container orchestration overview, basic AWS/GCP/Azure services, infra-as-code concepts.
- Techniques: deploy simple app to cloud VM or container service.

### Chapter 7.7 — Final Capstone Deployment (10 h)

- Deliverable: end‑to‑end reproducible project (data ingestion → model/analysis → API/dashboard) containerized and documented.

---

## Module 8 — MLOps, DataOps & AI Agents (52 h)

**Goal:** production ML lifecycle, pipelines, and basic intelligent agents.

### Chapter 8.1 — MLOps Foundations (14 h)

- Topics & Concepts: model versioning, experiment tracking (MLflow), data versioning (DVC), CI for ML.
- Techniques: reproducible runs, artifact storage, model registry basics.

### Chapter 8.2 — DataOps & Pipelines (12 h)

- Topics & Concepts: workflow orchestration (Airflow / Prefect), data contracts, monitoring data drift.
- Techniques: author DAGs, scheduling, retries, idempotency.

### Chapter 8.3 — AI Agents & LLM Integration (14 h)

- Topics & Concepts: agent patterns, prompt engineering, memory, tool use (retrieval augmentation).
- Tools: LangChain basics, OpenAI or other LLM APIs.
- Techniques: build simple assistant that answers queries over dataset.

### Chapter 8.4 — Security & Governance for ML (12 h)

- Topics & Concepts: privacy, model fairness basics, access control, auditing.
- Techniques: data access policies, minimal PII handling.

---

## Module 9 — Mastery, Optimization & Specialization (40 h)

**Goal:** optimize, profile, and build deep expertise in chosen domains.

### Chapter 9.1 — Performance & Profiling (12 h)

- Topics & Concepts: `cProfile`, `line_profiler`, memory profiling, algorithmic analysis.
- Techniques: bottleneck identification, vectorization, caching.

### Chapter 9.2 — Advanced Patterns & Design (12 h)

- Topics & Concepts: advanced concurrency, reactive patterns, complex design patterns.
- Techniques: system design for data apps.

### Chapter 9.3 — Specialized Projects (16 h)

- Deliverable: large portfolio item—for example, full MLOps pipeline or production-grade data platform.

---

### Completion: portfolio, docs & interview prep (10–20 h extra as needed)

---

### Notes & Governance (fixed rules)

- **Structure is fixed.** Only “Concepts/techniques” under each topic are adjustable.
- **Deliverables:** each Module includes at least one reproducible notebook/script + `output/` artifacts.
- **Assessment:** module checkpoints (quizzes, tests, projects) after each major module.
- **Tracking:** use Git and an issue tracker to log progress; keep all outputs under `output/`.
- **Flexibility:** you may re‑prioritize concept depth for a given topic (decrease/increase hours) without changing Module/Chapter/Topic order — but changes to hours require explicit confirmation.
