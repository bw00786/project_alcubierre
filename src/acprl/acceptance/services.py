"""Checks for PostgreSQL, Redis and the exposure of local services."""

import shutil
import subprocess
import uuid
from urllib.parse import urlsplit

import psycopg
import redis

from acprl.acceptance.results import Check, Criterion, Status
from acprl.config import Settings


def check_postgres(settings: Settings) -> Check:
    """Prove that pgvector ranks by distance, without leaving anything in the database."""
    try:
        with psycopg.connect(settings.database_url.get_secret_value(), connect_timeout=5) as conn:
            conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
            conn.commit()
            conn.execute("CREATE TEMP TABLE probe (id int, embedding vector(3)) ON COMMIT DROP")
            conn.execute("INSERT INTO probe VALUES (1, '[1,0,0]'), (2, '[0,1,0]')")
            nearest = conn.execute(
                "SELECT id FROM probe ORDER BY embedding <=> '[0.1,0.9,0]' LIMIT 1"
            ).fetchone()
            row = conn.execute(
                "SELECT current_setting('server_version'), extversion "
                "FROM pg_extension WHERE extname = 'vector'"
            ).fetchone()
    except psycopg.Error as error:
        return _failed("postgresql", f"{type(error).__name__}: {error}")
    if nearest != (2,) or row is None:
        return _failed("postgresql", f"vector search returned {nearest}")
    return Check(
        name="postgresql",
        criterion=Criterion.SERVICES,
        status=Status.PASS,
        detail="connection and pgvector nearest-neighbour search work",
        measurements={"server": row[0], "pgvector": row[1]},
    )


def check_redis(settings: Settings) -> Check:
    """Prove that an unacknowledged message is redelivered to another consumer."""
    stream = f"acprl:probe:{uuid.uuid4()}"
    client = redis.Redis.from_url(
        settings.redis_url.get_secret_value(), decode_responses=True, socket_timeout=5
    )
    try:
        client.xgroup_create(stream, "workers", id="0", mkstream=True)
        sent = client.xadd(stream, {"task": "probe"})
        client.xreadgroup("workers", "crashed-worker", {stream: ">"}, count=1)
        claimed = client.xautoclaim(stream, "workers", "healthy-worker", min_idle_time=0)[1]
        acknowledged = client.xack(stream, "workers", sent)
        server = client.info("server")["redis_version"]
    except redis.RedisError as error:
        return _failed("redis", f"{type(error).__name__}: {error}")
    finally:
        try:
            client.delete(stream)
        except redis.RedisError:
            pass
        client.close()
    if [message_id for message_id, _ in claimed] != [sent] or acknowledged != 1:
        return _failed("redis", "an unacknowledged message was not redelivered")
    return Check(
        name="redis",
        criterion=Criterion.SERVICES,
        status=Status.PASS,
        detail="Streams redeliver unacknowledged messages to another consumer",
        measurements={"server": server},
    )


def _failed(name: str, detail: str) -> Check:
    return Check(name=name, criterion=Criterion.SERVICES, status=Status.FAIL, detail=detail)


def exposed_listeners(lsof_output: str) -> list[str]:
    """Return the non-loopback addresses in ``lsof -Fn`` output."""
    addresses = {line[1:] for line in lsof_output.splitlines() if line.startswith("n")}
    loopback = ("127.", "localhost:", "[::1]:")
    return sorted(address for address in addresses if not address.startswith(loopback))


def check_exposure(settings: Settings) -> list[Check]:
    services = {
        "ollama": settings.ollama_base_url,
        "postgresql": settings.database_url.get_secret_value(),
        "redis": settings.redis_url.get_secret_value(),
    }
    return [_check_listener(name, urlsplit(url).port) for name, url in services.items()]


def _check_listener(name: str, port: int | None) -> Check:
    check = Check(
        name=f"{name}-binding",
        criterion=Criterion.SECURITY,
        status=Status.NOT_EVALUATED,
        detail="the listener could not be inspected",
        measurements={"port": port},
    )
    lsof = shutil.which("lsof")
    if lsof is None or port is None:
        return check
    result = subprocess.run(  # noqa: S603 - fixed arguments and an integer port
        [lsof, "-nP", "-Fn", f"-iTCP:{port}", "-sTCP:LISTEN"],
        capture_output=True,
        text=True,
        timeout=10,
    )
    if not result.stdout:
        return check
    exposed = exposed_listeners(result.stdout)
    if exposed:
        check.status = Status.WARN
        check.detail = (
            f"listens on {', '.join(exposed)}, so other machines on the network can reach it"
        )
    else:
        check.status, check.detail = Status.PASS, "listens on loopback only"
    return check
