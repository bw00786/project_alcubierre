"""Requires `docker compose up -d --wait`."""

import uuid
from typing import TypedDict

import psycopg
import pytest
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.graph import END, START, StateGraph
from psycopg import sql

from acprl.acceptance.results import Status
from acprl.acceptance.services import check_postgres, check_redis

pytestmark = pytest.mark.integration


def test_postgres_and_redis_probes_pass(settings):
    for check in (check_postgres(settings), check_redis(settings)):
        assert check.status is Status.PASS, check.detail


def test_unreachable_services_fail_without_raising(settings):
    offline = settings.model_copy(
        update={
            "database_url": type(settings.database_url)("postgresql://x:y@127.0.0.1:1/x"),
            "redis_url": type(settings.redis_url)("redis://127.0.0.1:1/0"),
        }
    )
    assert check_postgres(offline).status is Status.FAIL
    assert check_redis(offline).status is Status.FAIL


class State(TypedDict):
    steps: list[str]


def test_workflow_resumes_from_postgres_after_a_restart(settings):
    """Dependency proof for Phase 1 recovery: a new process continues where the old one stopped."""
    url = settings.database_url.get_secret_value()
    schema = f"probe_{uuid.uuid4().hex}"
    config = {"configurable": {"thread_id": "campaign"}}
    executed = []

    def build(saver):
        graph = StateGraph(State)
        for name in ("propose", "verify"):

            def step(state, name=name):
                executed.append(name)
                return {"steps": [*state["steps"], name]}

            graph.add_node(name, step)
        graph.add_edge(START, "propose")
        graph.add_edge("propose", "verify")
        graph.add_edge("verify", END)
        return graph.compile(checkpointer=saver, interrupt_before=["verify"])

    with psycopg.connect(url, autocommit=True) as admin:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
        try:
            scoped = f"{url}?options=-csearch_path%3D{schema}"
            with PostgresSaver.from_conn_string(scoped) as saver:
                saver.setup()
                build(saver).invoke({"steps": []}, config)
            with PostgresSaver.from_conn_string(scoped) as saver:
                result = build(saver).invoke(None, config)
        finally:
            admin.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
    assert result["steps"] == ["propose", "verify"]
    assert executed == ["propose", "verify"]
