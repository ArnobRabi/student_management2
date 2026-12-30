import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Workbench-এর user/password বদলালে এখানে (বা DATABASE_URL env দিয়ে) বদলাও
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://student_database_kpcv_user:B55FE5idfPZ4gqKWBnqakgai06265uWW@dpg-dcq9m83rjlhs73fl058g-a.ohio-postgres.render.com/student_database_kpcv",
)
# sqlite শুধু test-এর জন্য, তার একটা extra option লাগে
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
