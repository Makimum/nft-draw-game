import os
import sys
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import create_app, db  # noqa

config = context.config
fileConfig(config.config_file_name)

target_metadata = db.metadata


def run_migrations_online():
    app = create_app()
    with app.app_context():
        connectable = db.engine
        with connectable.connect() as connection:
            context.configure(connection=connection, target_metadata=target_metadata, compare_type=True)
            with context.begin_transaction():
                context.run_migrations()


def run_migrations_offline():
    raise NotImplementedError('Offline mode not supported')


run_migrations_online()
