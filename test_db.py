import psycopg2
import os

url = "postgresql://postgres:civicsetusihhackathon@db.zbstvidfkctmhcimvxyc.supabase.co:5432/postgres?sslmode=require"

try:
    conn = psycopg2.connect(url)
    print("✅ Connected successfully!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)
