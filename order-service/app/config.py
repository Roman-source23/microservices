from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    database_url: str = (
        'postgresql+psycopg2://catalog:catalog@127.0.0.1:5433/catalog'
    )
    catalog_service_url: str = 'http://127.0.0.1:8001'
    payment_service_url: str = 'http://127.0.0.1:8003'
    rabbitmq_url: str ='amqp://guest:guest@localhost:5672'
    payment_succeeded_routing_key: str = 'payment.succeeded'
    payment_queue_name: str = 'payment.results'
    payment_exchange_name: str = 'payment.event'
    


settings = Settings()


class NotFoundError(Exception):
    pass
