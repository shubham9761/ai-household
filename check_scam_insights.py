from app.db.database import engine

from sqlalchemy import text

with engine.connect() as conn:

    result = conn.execute(
        text(
            """
            SELECT id,
                   insight_type
            FROM ai_insights
            """
        )
    )

    for row in result:

        print(
            row[0],
            row[1]
        )