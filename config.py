import os
from dotenv import load_dotenv

load_dotenv(override=True)

DB_ENGINE_MAPPER: dict[str, str] = {
    "postgresql": "postgresql+psycopg2",
    "mysql": "mysql+pymysql",
}


DB: str = os.getenv("DB", "postgresql")
DB_USER: str = os.getenv("DB_USER", "")
DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
DB_HOST: str = os.getenv("DB_HOST", "")
DB_PORT: str = os.getenv("DB_PORT", "3306")
DB_ENGINE: str = DB_ENGINE_MAPPER.get(DB, "postgresql")
DB_NAME: str = os.getenv("DB_NAME", "bloodlink")

DATABASE_URI_FORMAT: str = (
    "{db_engine}://{user}:{password}@{host}:{port}/{database}"
)

DATABASE_URI: str = os.getenv(
    "DATABASE_URI",
    DATABASE_URI_FORMAT.format(
        db_engine=DB_ENGINE,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    ),
)
