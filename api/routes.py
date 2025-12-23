"""
API Routes - Wraps existing analytics functions
Imports and reuses functions from src/ without modification
"""

import sys
import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import pandas as pd
from io import StringIO

# Add parent src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# Import existing analytics functions (DO NOT MODIFY)
from data_ingestion import fetch_table
from financial_analysis import total_transactions_per_user
from credit_risk_engine import calculate_credit_risk

router = APIRouter()

# ============ Response Models ============
class HealthResponse(BaseModel):
    status: str
    database: str
    version: str

class UserResponse(BaseModel):
    user_id: int
    full_name: str
    age: int
    city: str

class TransactionRow(BaseModel):
    user_id: int
    amount: float
    full_name: str = None

class CreditRiskRow(BaseModel):
    user_id: int
    amount: float
    risk: str
    full_name: str = None

# ============ Health & Status ============
@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint - verifies database connectivity
    """
    try:
        # Quick test: fetch one row from users table
        users_df = fetch_table("users")
        is_connected = len(users_df) >= 0  # Connection successful if no error
        return HealthResponse(
            status="healthy" if is_connected else "no_data",
            database="Oracle 19c (ORCLPDB)",
            version="1.0.0"
        )
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Database connection failed: {str(e)}"
        )

# ============ Data Endpoints ============
@router.get("/users", response_model=List[Dict[str, Any]])
async def get_users():
    """
    Get list of all users from database
    """
    try:
        users_df = fetch_table("users")
        if users_df.empty:
            return []
        return users_df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/accounts")
async def get_accounts():
    """
    Get list of all bank accounts
    """
    try:
        accounts_df = fetch_table("bank_accounts")
        if accounts_df.empty:
            return []
        return accounts_df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/transactions")
async def get_transactions():
    """
    Get list of all transactions
    """
    try:
        txns_df = fetch_table("transactions")
        if txns_df.empty:
            return []
        return txns_df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============ Analytics Endpoints ============
@router.get("/analytics/transactions", response_model=List[Dict[str, Any]])
async def get_transaction_analytics():
    """
    Get total transactions per user
    Calls: total_transactions_per_user() from financial_analysis.py
    """
    try:
        result_df = total_transactions_per_user()
        if result_df.empty:
            return []
        return result_df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics/credit-risk", response_model=List[Dict[str, Any]])
async def get_credit_risk_analytics():
    """
    Get credit risk assessment for all users
    Calls: calculate_credit_risk() from credit_risk_engine.py
    
    Risk Levels:
    - Low: amount < 50,000
    - Medium: 50,000 ≤ amount < 100,000
    - High: amount ≥ 100,000
    """
    try:
        result_df = calculate_credit_risk()
        if result_df.empty:
            return []
        return result_df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics/credit-risk/summary")
async def get_credit_risk_summary():
    """
    Get credit risk distribution summary
    """
    try:
        result_df = calculate_credit_risk()
        if result_df.empty:
            return {"low": 0, "medium": 0, "high": 0, "total": 0}
        
        risk_counts = result_df['risk'].value_counts().to_dict()
        return {
            "low": int(risk_counts.get('Low', 0)),
            "medium": int(risk_counts.get('Medium', 0)),
            "high": int(risk_counts.get('High', 0)),
            "total": len(result_df)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============ User-Specific Endpoints ============
@router.get("/user/{user_id}")
async def get_user_details(user_id: int):
    """
    Get specific user details
    """
    try:
        users_df = fetch_table("users")
        user = users_df[users_df['user_id'] == user_id]
        if user.empty:
            raise HTTPException(status_code=404, detail="User not found")
        return user.iloc[0].to_dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/user/{user_id}/risk")
async def get_user_risk(user_id: int):
    """
    Get credit risk assessment for a specific user
    """
    try:
        result_df = calculate_credit_risk()
        user_risk = result_df[result_df['user_id'] == user_id]
        if user_risk.empty:
            raise HTTPException(status_code=404, detail="User risk data not found")
        return user_risk.iloc[0].to_dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/user/{user_id}/transactions")
async def get_user_transactions(user_id: int):
    """
    Get transaction details for a specific user
    """
    try:
        result_df = total_transactions_per_user()
        user_txns = result_df[result_df['user_id'] == user_id]
        if user_txns.empty:
            raise HTTPException(status_code=404, detail="No transactions found for user")
        return user_txns.iloc[0].to_dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
