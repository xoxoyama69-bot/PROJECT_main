import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

# Database URI from init_letta_db.py
DATABASE_URL = "postgresql+asyncpg://letta:letta_pass@localhost:5433/letta"

async def inspect():
    engine = create_async_engine(DATABASE_URL)
    
    async with engine.connect() as conn:
        print("Inspecting 'messages' table columns for sequence_id...")
        result = await conn.execute(text(
            "SELECT column_name, data_type, is_nullable, column_default, is_identity "
            "FROM information_schema.columns "
            "WHERE table_name = 'messages' AND column_name = 'sequence_id';"
        ))
        rows = result.fetchall()
        for row in rows:
            print(f"Column: {row}")

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(inspect())
