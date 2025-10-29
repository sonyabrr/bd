from pydantic_settings import BaseSettings


class DatabaseSettings(BaseSettings):
    host: str = "localhost"
    port: int = 5432
    name: str
    user: str
    password: str

    class Config:
        env_file = ".env"
        env_prefix = "db_"
