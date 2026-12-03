import os

import psycopg
import redis
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        service="infrastructure-lab",
        version="2.0.0"
    )


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.get("/db")
def database():
    try:
        with psycopg.connect(
            host=os.getenv("DB_HOST", "postgres"),
            port=5432,
            dbname=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "appuser"),
            password=os.environ["DB_PASSWORD"],
            connect_timeout=5
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                cur.fetchone()

        return jsonify(postgres="ok"), 200

    except Exception:
        app.logger.exception("PostgreSQL connection failed")
        return jsonify(postgres="error"), 503


@app.get("/redis")
def redis_health():
    try:
        client = redis.Redis(
            host=os.getenv("REDIS_HOST", "redis"),
            port=6379,
            socket_connect_timeout=5,
            socket_timeout=5
        )
        client.ping()

        return jsonify(redis="ok"), 200

    except Exception:
        app.logger.exception("Redis connection failed")
        return jsonify(redis="error"), 503
