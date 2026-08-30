# ESGFIN Insight

A multi-tenant ESG (Environmental, Social, Governance) and Financial Intelligence Assessment Platform for companies.

## Project Purpose
Build a robust, multi-tenant assessment platform that evaluates companies based on their ESG compliance and financial strength. It acts as an intelligence suite where analysts can upload documents, trigger OCR/extraction pipelines, and generate deterministic scores and recommendations.

## Features
- **Multi-Tenancy**: Built from the ground up to support any company. Complete data isolation using SQLAlchemy Mixins and row-level checks.
- **RBAC**: Super Admin, Company Admin, Analyst, and Viewer roles.
- **Document Pipeline**: Upload BRSR reports, Financial Statements (PDFs and Excels) and process them asynchronously.
- **Deterministic Scoring**: Transparent scoring model that uses predefined benchmarks for financial ratios and verifiable indicators for ESG evidence.
- **Extensible AI**: Implements an `LLMProvider` abstraction layer allowing plug-and-play integration of OpenAI, Gemini, or local models in the future.

## Tech Stack
- **Backend**: FastAPI, SQLAlchemy 2.0, Alembic, SQLite/PostgreSQL, Celery
- **Frontend**: React, Vite, TailwindCSS
- **Document Processing**: PyMuPDF, pdfplumber, pandas, openpyxl

## Setup Instructions

### Backend
1. Navigate to the `backend/` directory.
2. Create a virtual environment: `python -m venv .venv` and activate it.
3. Install dependencies: `pip install -r requirements.txt`
4. Set up the `.env` file (see `.env.example`). By default, it uses SQLite for ease of setup.
5. Run migrations: `alembic upgrade head`
6. Seed test data: `python -m app.seed`
7. Start the server: `uvicorn app.main:app --reload`
8. Run the Celery worker (optional): `celery -A app.core.celery_app worker --loglevel=info`

### Frontend
1. Navigate to the `frontend/` directory.
2. Install dependencies: `npm install`
3. Start the dev server: `npm run dev`

## Known Limitations & Environment Constraints
- **Database Backend**: The application is configured to use SQLite out-of-the-box due to local Windows environment constraints (missing Docker, inaccessible PostgreSQL ports). The codebase is fully compatible with PostgreSQL and Redis. To switch to production DBs, simply update `DATABASE_URL` and `REDIS_URL` in the `.env` file.
- **Document Processing**: For demonstration purposes, OCR relies on basic PDF text extraction. Full integration of vision models or complex table extraction is pending.

## Scoring Methodology
- **Financial Ratios**: Scores 10 points if the ratio meets or exceeds the industry benchmark min value, else 5 points.
- **ESG Indicators**: Scores 10 points if evidence is provided and manually verified by an analyst, 5 points if provided but unverified, and 0 points if omitted.
- **Integrated Score**: A weighted average (50/50 by default) of the Financial and ESG scores.
