from backend.app.db.database import Base
from backend.app.models.ticket import Ticket

import pytest
from dotenv import load_dotenv

import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.db.database import get_db
from backend.app.api.dependencies import get_classifier

load_dotenv()

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError("Database URL is missing")

url = make_url(TEST_DATABASE_URL)

if (url.database != "smartdesk_test_db"
        or url.host != "127.0.0.1"
        or url.port != 5434
):
    raise RuntimeError("Database URL is invalid")

engine = create_engine(TEST_DATABASE_URL)

TestingLocalSession = sessionmaker(bind=engine)


@pytest.fixture(scope="function")
def db_session(setup_database):
    connection = engine.connect()
    transaction = connection.begin()

    session = TestingLocalSession(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture(scope="session")
def setup_database():
    Base.metadata.create_all(bind=engine)

    try:
        yield
    finally:
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_classifier] = lambda: None

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
        app.dependency_overrides.pop(get_classifier, None)