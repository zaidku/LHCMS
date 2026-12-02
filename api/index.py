"""Vercel entry point: the Case Service as one serverless Flask app (see vercel.json).

The tables are created on the first start against DATABASE_URL (Postgres) by init_db, so a new database needs
no separate setup step. Sign-in tokens are checked with the UMS at UMS_URL.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402,F401  (built once at import, with the production settings on Vercel)
