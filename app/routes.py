from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Query
from app.schemas import Document, Query, LogResponse
from app.services import find_relevant_sentence, verify_result

router = APIRouter()


@router.post("/documents/query", response_model=Query)
def query_document(
    request: Document,
    db: Session = Depends(get_db)
):
    try:
        sentence, score = find_relevant_sentence(
            request.text_chunk,
            request.query
        )

        verification = verify_result(score)

        log = Query(
            text_chunk=request.text_chunk,
            query=request.query,
            relevant_sentence=sentence,
            verification=verification,
            similarity_score=score
        )

        db.add(log)
        db.commit()
        db.refresh(log)

        return Query(
            id=log.id,
            relevant_sentence=sentence,
            verification=verification,
            similarity_score=score
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to process document query"
        )


@router.get("/logs", response_model=list[LogResponse])
def get_logs(
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    return (
        db.query(Query)
        .order_by(Query.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )