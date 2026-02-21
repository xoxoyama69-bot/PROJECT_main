import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from letta.orm.base import Base
from letta.orm import *  # Import all models to register them with Base

# Database URI
DATABASE_URL = "postgresql+asyncpg://letta:letta_pass@localhost:5433/letta"

async def init_db():
    print(f"Connecting to database: {DATABASE_URL}")
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    async with engine.begin() as conn:
        print("Creating tables...")
        # create_all is a sync method, so we run it in a sync context or use run_sync
        await conn.run_sync(Base.metadata.create_all)
        print("Tables created successfully.")

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(init_db())
