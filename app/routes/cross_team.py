import logging
from threading import Lock

from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse
from sqlalchemy import delete
from sqlalchemy.orm import Session

from .. import clock
from ..auth import require_token
from ..coverage_runtime import code_coverage_measure, start_session_coverage
from ..database import get_db
from ..models import AuditEntry, ReportRecord, Ticket, TicketExtension
from ..schemas import SessionResponse, SystemTestReportResponse, SystemTestSetupRequest
from ..test_sessions import create_session, get_session, remove_session

router = APIRouter(prefix="/test", tags=["cross-team-testing"])
logger = logging.getLogger(__name__)

# The shared Pod K project endpoints do not carry a session ID. The database,
# clock and coverage are global, so only one suite can own them until its
# first system report is retrieved. Never reset a running suite's state.
_session_lock = Lock()
_active_session_id: str | None = None
_coverage_session_id: str | None = None


def _error(status: int, message: str):
    return JSONResponse(status_code=status, content={"message": message, "source": "system"})


@router.post(
    "/setup",
    response_model=SessionResponse,
    status_code=201,
    dependencies=[Depends(require_token)],
)
def setup_system_test(body: SystemTestSetupRequest, db: Session = Depends(get_db)):
    """Prepare a clean target state for one externally supplied test session."""
    global _active_session_id, _coverage_session_id

    with _session_lock:
        if get_session(body.session_id) is not None:
            return _error(409, "session_id already exists")
        if _active_session_id is not None:
            return _error(409, "Another test session is active; retrieve its system report first.")
        session = create_session(body.session_id)
        _active_session_id = body.session_id
        previous_id = _coverage_session_id

    try:
        # Preserve the previous session's final measurement before resetting
        # the global instrumentation for the new session.
        if previous_id is not None:
            previous = get_session(previous_id)
            if previous is not None:
                with _session_lock:
                    previous.coverage = code_coverage_measure()

        db.execute(delete(AuditEntry))
        db.execute(delete(ReportRecord))
        db.execute(delete(TicketExtension))
        db.execute(delete(Ticket))
        db.commit()
        clock.clear_fixed()
        start_session_coverage()

        with _session_lock:
            _coverage_session_id = body.session_id
            session.ready = True
    except Exception:
        db.rollback()
        logger.exception("System test setup failed")
        with _session_lock:
            remove_session(body.session_id)
            _active_session_id = None
            _coverage_session_id = None
        return _error(500, "Could not prepare test session.")

    return {"session_id": body.session_id}


@router.get(
    "/report",
    response_model=SystemTestReportResponse,
    dependencies=[Depends(require_token)],
)
def get_system_test_report(session_id: str = Query(min_length=1)):
    global _active_session_id

    with _session_lock:
        session = get_session(session_id)
        if session is None:
            return _error(404, "Unknown test session")
        if not session.ready:
            return _error(409, "Test session is still preparing")

        try:
            # A new setup is in progress or has started measuring a different
            # session: return the saved measurement rather than mixing coverage.
            if session_id == _coverage_session_id and _active_session_id in (None, session_id):
                session.coverage = code_coverage_measure()
            if session.coverage is None:
                return _error(500, "Code coverage is unavailable for this session.")
        except Exception:
            logger.exception("System coverage retrieval failed")
            return _error(500, "Could not measure code coverage.")
        finally:
            if _active_session_id == session_id:
                _active_session_id = None

        return {"session_id": session_id, "coverage": {"code": session.coverage}}
