# Consent-Based Financial Analytics & Credit Risk Engine

**A production-grade fintech platform for transaction analytics and credit risk assessment using Oracle Database 19c and Python FastAPI.**

![Status](https://img.shields.io/badge/status-production--ready-brightgreen)
![Python](https://img.shields.io/badge/python-3.x-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.104+-green)
![Oracle](https://img.shields.io/badge/oracle-19c-red)

---

## 📋 Project Overview

This project provides a complete fintech analytics stack:

- **Backend**: Python FastAPI wrapping Oracle 19c analytics
- **Frontend**: Modern HTML/CSS/JS dashboard
- **Database**: Oracle 19c with users, accounts, and transactions
- **Analytics**: Transaction aggregation, credit risk scoring
- **Visualization**: Risk distribution charts and data tables

### Key Features

✅ Real-time transaction analytics  
✅ Deterministic credit risk scoring (Low/Medium/High)  
✅ REST API endpoints for all analytics  
✅ Interactive web dashboard  
✅ Production-grade error handling  
✅ Oracle 19c integration with oracledb (thin mode)  

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND LAYER                           │
│  (HTML + CSS + JavaScript Dashboard)                        │
│  - index.html (Transaction Analytics)                       │
│  - dashboard.html (Credit Risk Assessment)                  │
│  - app.js (API Communication)                               │
└──────────────────────┬──────────────────────────────────────┘
                       │ REST API (JSON)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                    FASTAPI BACKEND                          │
│  (api/main.py + api/routes.py)                              │
│  ├─ GET /health (Database health check)                     │
│  ├─ GET /users (All users)                                  │
│  ├─ GET /accounts (All accounts)                            │
│  ├─ GET /transactions (All transactions)                    │
│  ├─ GET /analytics/transactions (Aggregated per user)       │
│  ├─ GET /analytics/credit-risk (Risk assessment)            │
│  └─ GET /user/{id}/risk (User-specific risk)                │
└──────────────────────┬──────────────────────────────────────┘
                       │ SQL Queries
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  ANALYTICS LAYER                            │
│  (src/financial_analysis.py + src/credit_risk_engine.py)    │
│  ├─ total_transactions_per_user()                           │
│  └─ calculate_credit_risk()                                 │
└──────────────────────┬──────────────────────────────────────┘
                       │ pandas + SQL
                       │
┌──────────────────────▼──────────────────────────────────────┐
│               DATA INGESTION LAYER                          │
│  (src/data_ingestion.py)                                    │
│  ├─ fetch_table(table_name)                                 │
│  └─ Column normalization (UPPERCASE → lowercase)            │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│          DATABASE CONNECTION LAYER                          │
│  (src/db_connection.py)                                     │
│  └─ get_connection() [oracledb thin mode]                   │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│          ORACLE DATABASE 19c (ORCLPDB)                      │
│  ├─ users (user_id, full_name, age, city, created_at)      │
│  ├─ bank_accounts (account_id, user_id, bank_name, ...)    │
│  └─ transactions (txn_id, account_id, amount, ...)          │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Project Structure

```
consent-based-financial-analytics/
├── api/                          # FastAPI Backend
│   ├── main.py                  # App initialization & CORS config
│   └── routes.py                # All API endpoints
│
├── src/                          # Analytics Logic (Locked - Do Not Modify)
│   ├── db_connection.py         # Oracle connection manager
│   ├── data_ingestion.py        # fetch_table() function
│   ├── financial_analysis.py    # total_transactions_per_user()
│   ├── credit_risk_engine.py    # calculate_credit_risk()
│   ├── consent_check.py         # Placeholder
│   ├── config.py                # Placeholder
│   └── plotting.py              # Visualization logic
│
├── frontend/                     # Web Dashboard
│   ├── index.html               # Dashboard home
│   ├── dashboard.html           # Credit risk page
│   ├── app.js                   # API client & common logic
│   ├── dashboard.js             # Dashboard-specific logic
│   └── style.css                # Styling
│
├── data/                         # Sample Data
│   ├── raw/
│   │   └── transactions.csv
│   └── processed/
│
├── outputs/                      # Generated Reports & Plots
│   ├── reports/
│   │   ├── total_transactions_per_user.csv
│   │   └── credit_risk_report.csv
│   └── plots/
│       └── credit_risk_distribution.png
│
├── database/                     # SQL Schema & Queries
│   ├── schema.sql
│   └── sample_queries.sql
│
├── notebooks/                    # Jupyter Notebooks
│   └── exploration.ipynb
│
├── requirements.txt              # Python dependencies (all)
├── requirements-api.txt          # FastAPI dependencies
├── README.md                     # This file
└── .env.example                  # Environment variables template
```

---

## 🚀 Quick Start (Local Development)

### 1. Prerequisites

- Python 3.8+
- Oracle Database 19c (ORCLPDB)
- oracledb Oracle Client or Oracle Instant Client

### 2. Setup Python Environment

```bash
# Clone/navigate to project
cd consent-based-financial-analytics

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements-api.txt
```

### 3. Configure Database Connection

Edit `src/db_connection.py` with your Oracle credentials:

```python
def get_connection():
    conn = oracledb.connect(
        user="YOUR_USER",
        password="YOUR_PASSWORD",
        dsn="localhost:1521/ORCLPDB"
    )
    return conn
```

### 4. Run Backend API

```bash
# From project root
cd api
python main.py

# API will be available at:
# - http://localhost:8000
# - Swagger UI: http://localhost:8000/docs
# - OpenAPI JSON: http://localhost:8000/openapi.json
```

### 5. Open Frontend

```bash
# In another terminal
cd frontend

# Using Python's built-in server
python -m http.server 8001

# Or use any static file server
# Frontend available at: http://localhost:8001
```

### 6. Test the Pipeline

```bash
# Verify all analytics work
python src/data_ingestion.py
python src/financial_analysis.py
python src/credit_risk_engine.py
python src/plotting.py
```

---

## 📡 API Endpoints

### Health & Status

**GET /health**
```bash
curl http://localhost:8000/health
```
Response:
```json
{
  "status": "healthy",
  "database": "Oracle 19c (ORCLPDB)",
  "version": "1.0.0"
}
```

### Data Endpoints

**GET /users** - All users
```bash
curl http://localhost:8000/users
```

**GET /accounts** - All bank accounts
```bash
curl http://localhost:8000/accounts
```

**GET /transactions** - All transactions
```bash
curl http://localhost:8000/transactions
```

### Analytics Endpoints

**GET /analytics/transactions** - Transaction totals per user
```bash
curl http://localhost:8000/analytics/transactions
```
Response:
```json
[
  {
    "user_id": 1,
    "amount": 125000.50,
    "full_name": "John Doe",
    "age": 32,
    "city": "Mumbai"
  }
]
```

**GET /analytics/credit-risk** - Credit risk assessment
```bash
curl http://localhost:8000/analytics/credit-risk
```
Response:
```json
[
  {
    "user_id": 1,
    "amount": 125000.50,
    "risk": "High",
    "full_name": "John Doe",
    "age": 32,
    "city": "Mumbai"
  }
]
```

**GET /analytics/credit-risk/summary** - Risk distribution
```bash
curl http://localhost:8000/analytics/credit-risk/summary
```
Response:
```json
{
  "low": 45,
  "medium": 23,
  "high": 12,
  "total": 80
}
```

### User-Specific Endpoints

**GET /user/{user_id}** - Specific user details
```bash
curl http://localhost:8000/user/1
```

**GET /user/{user_id}/risk** - User's credit risk
```bash
curl http://localhost:8000/user/1/risk
```

**GET /user/{user_id}/transactions** - User's transaction total
```bash
curl http://localhost:8000/user/1/transactions
```

---

## 💳 Credit Risk Scoring Logic

The credit risk engine classifies users into 3 categories based on total transaction amount:

| Risk Level | Criteria | Description |
|-----------|----------|-------------|
| **Low** | Amount < ₹50,000 | Low financial activity, minimal risk |
| **Medium** | ₹50,000 - ₹100,000 | Moderate financial activity |
| **High** | Amount ≥ ₹100,000 | High financial activity, requires monitoring |

---

## 🧪 Testing the System

### Manual API Testing (using curl)

```bash
# Check if API is running
curl http://localhost:8000/health

# Get all users
curl http://localhost:8000/users | jq

# Get risk data
curl http://localhost:8000/analytics/credit-risk | jq

# Get specific user risk
curl http://localhost:8000/user/1/risk | jq
```

### Automated Testing

```bash
# Run all analytics scripts
python src/data_ingestion.py
python src/financial_analysis.py
python src/credit_risk_engine.py

# Check generated reports
ls outputs/reports/
ls outputs/plots/
```

---

## 🌐 Deployment Guide

### Backend Deployment (Render/Railway/Fly.io)

#### Option 1: Render.com

1. **Push code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Create Render Service**
   - Go to [render.com](https://render.com)
   - New → Web Service
   - Connect GitHub repo
   - Environment: Python
   - Build: `pip install -r requirements-api.txt`
   - Start: `cd api && python main.py`

3. **Add Environment Variables**
   - `DB_USER`: Oracle username
   - `DB_PASSWORD`: Oracle password
   - `DB_DSN`: Oracle connection string

4. **Update API endpoint in frontend**
   ```javascript
   const API_BASE_URL = 'https://your-app-name.onrender.com';
   ```

#### Option 2: Railway.app

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Deploy
railway up
```

### Frontend Deployment (Netlify/Vercel)

#### Option 1: Netlify

1. Push frontend files to GitHub
2. Go to [netlify.com](https://netlify.com)
3. New site from Git
4. Select repo
5. Deploy

#### Option 2: Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel

# Set environment variable for API URL
vercel env add API_URL https://your-backend-url.com
```

### Database Deployment

For production, ensure:
- Oracle Database 19c is running on a secure cloud instance (e.g., AWS RDS, Oracle Cloud)
- Network is restricted to backend servers
- Connection strings use environment variables
- Credentials are never hardcoded

---

## 🔒 Security Considerations

### Before Production Deployment

- [ ] Move database credentials to environment variables (`.env` file)
- [ ] Restrict CORS to specific frontend domains
- [ ] Add API authentication (JWT tokens)
- [ ] Enable HTTPS/SSL on all endpoints
- [ ] Use secrets management (AWS Secrets Manager, etc.)
- [ ] Implement rate limiting
- [ ] Add input validation to all API routes
- [ ] Enable database connection pooling
- [ ] Regular security audits

### Environment Variables (.env)

```bash
# Backend (.env)
DB_USER=APP_SHIVAM
DB_PASSWORD=your_secure_password
DB_DSN=your_oracle_host:1521/ORCLPDB
ENVIRONMENT=production
CORS_ORIGINS=https://yourdomain.com
```

---

## 📊 Data Model

### users table
```sql
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    full_name VARCHAR(255),
    age INT,
    city VARCHAR(100),
    created_at TIMESTAMP
);
```

### bank_accounts table
```sql
CREATE TABLE bank_accounts (
    account_id INT PRIMARY KEY,
    user_id INT,
    bank_name VARCHAR(100),
    account_type VARCHAR(50),
    account_open_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
```

### transactions table
```sql
CREATE TABLE transactions (
    txn_id INT PRIMARY KEY,
    account_id INT,
    txn_date DATE,
    description VARCHAR(255),
    amount DECIMAL(12,2),
    txn_type VARCHAR(20),
    category VARCHAR(50),
    created_at TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES bank_accounts(account_id)
);
```

---

## 🔄 Data Flow

1. **Data Ingestion** (`src/data_ingestion.py`)
   - Connects to Oracle via `get_connection()`
   - Fetches users, accounts, transactions tables
   - Normalizes columns to lowercase
   - Returns pandas DataFrames

2. **Financial Analysis** (`src/financial_analysis.py`)
   - Joins users → bank_accounts → transactions
   - Aggregates total transaction amount per user
   - Returns DataFrame with user details + totals
   - Saves CSV to `outputs/reports/total_transactions_per_user.csv`

3. **Credit Risk Scoring** (`src/credit_risk_engine.py`)
   - Calls `total_transactions_per_user()`
   - Applies risk classification logic
   - Assigns Low/Medium/High risk labels
   - Saves CSV to `outputs/reports/credit_risk_report.csv`

4. **API Exposure** (`api/routes.py`)
   - FastAPI routes import analytics functions
   - Convert results to JSON responses
   - Serve via REST endpoints

5. **Frontend Visualization** (`frontend/`)
   - Fetches data from API endpoints
   - Renders interactive dashboard
   - Shows risk distribution chart
   - Displays data tables with sorting/filtering

---

## 🛠️ Development & Debugging

### Enable Debug Logging

Edit `api/main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check Database Connectivity

```python
# Run interactively
python

>>> from src.db_connection import get_connection
>>> conn = get_connection()
>>> print("Connected!")
>>> conn.close()
```

### Test Analytics Functions

```python
from src.financial_analysis import total_transactions_per_user
from src.credit_risk_engine import calculate_credit_risk

df1 = total_transactions_per_user()
print(f"Users: {len(df1)}")
print(df1.head())

df2 = calculate_credit_risk()
print(f"Risk distribution:\n{df2['risk'].value_counts()}")
```

### View API Docs

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

---

## 📈 Performance Optimization

### Current Optimizations
- Connection pooling ready (via try/finally)
- Lazy data loading (fetch only when needed)
- CSV caching in `outputs/reports/`

### Future Improvements
- [ ] Implement connection pool with oracledb
- [ ] Add caching layer (Redis)
- [ ] Implement pagination for large datasets
- [ ] Database query optimization (indexes)
- [ ] Frontend lazy loading for large tables

---

## 🤝 Contributing

1. Never modify existing analytics functions in `src/`
2. Keep API routes clean and focused
3. Add proper error handling
4. Document new endpoints in README
5. Test end-to-end before committing

---

## 📝 License

This project is for educational and demonstration purposes.

---

## 🆘 Troubleshooting

### Issue: "Database connection failed"
**Solution**: Verify Oracle credentials in `src/db_connection.py` and ensure database is running.

### Issue: "API endpoint returns empty data"
**Solution**: Check that Oracle tables have data. Run `python src/data_ingestion.py` to verify.

### Issue: "CORS error when fetching from frontend"
**Solution**: Frontend and backend must be on same protocol (http/https). Update CORS in `api/main.py` if needed.

### Issue: "Frontend shows 'No data available'"
**Solution**: 
1. Check backend is running: `curl http://localhost:8000/health`
2. Verify API URL in `frontend/app.js`: `const API_BASE_URL = 'http://localhost:8000';`
3. Check browser console for errors (F12 → Console tab)

### Issue: "Command not found: python" on Linux/macOS
**Solution**: Use `python3` instead of `python`, or create alias: `alias python=python3`

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review API docs: http://localhost:8000/docs
3. Check console logs (backend) and browser console (frontend)

---

**Last Updated**: December 23, 2025  
**Version**: 1.0.0  
**Status**: Production Ready ✅
