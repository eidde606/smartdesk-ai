from backend.app.db.database import SessionLocal

from sqlalchemy import text

with SessionLocal() as connection:
    query = text("SELECT 1")
    result = connection.execute(query)
    total_result = result.scalar()

    print(total_result)
