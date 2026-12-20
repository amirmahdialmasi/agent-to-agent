"""Database infrastructure tests."""

from app.database.models import Workflow, WorkflowState
from app.database.session import Database


async def test_database_initialisation_creates_tables(test_database: Database):
    assert await test_database.healthcheck() is True
    assert test_database.dialect == "sqlite"
    assert "workflows" in await test_database.list_tables()


async def test_workflow_persistence_round_trip(test_database: Database):
    async with test_database.session_factory() as session:
        workflow = Workflow(title="Foundation smoke test", description="Verify SQLite")
        session.add(workflow)
        await session.commit()
        await session.refresh(workflow)
        workflow_id = workflow.id
        assert workflow.state is WorkflowState.CREATED

    async with test_database.session_factory() as session:
        stored = await session.get(Workflow, workflow_id)
        assert stored is not None
        assert stored.title == "Foundation smoke test"
        assert stored.state is WorkflowState.CREATED
        assert stored.created_at is not None


def test_workflow_states_match_readme_specification():
    assert [state.value for state in WorkflowState] == [
        "CREATED",
        "ANALYZING",
        "WAITING_FOR_CLARIFICATION",
        "PLANNING",
        "WAITING_FOR_APPROVAL",
        "BUILDING",
        "TESTING",
        "DEBUGGING",
        "COMPLETED",
        "FAILED",
        "CANCELLED",
    ]
