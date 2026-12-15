from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file= ".env"
    )
    database_url: str
    secret: str
    access_token_ex: int
    refresh_token_ex: int
    algorithm: str


settings = Settings()