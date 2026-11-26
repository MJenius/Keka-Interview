import logging

from fastapi import APIRouter, HTTPException, status

from app.models import SampleRequest, SampleResponse
from app.services import add_leave

router = APIRouter()
logger = logging.getLogger(__name__)


#@router.post("/sample", response_model=SampleResponse, status_code=status.HTTP_201_CREATED)
# def post_sample(request: SampleRequest) -> SampleResponse:
#     try:
#         item = create_sample(request)
#     except ValueError as exc:
#         logger.info("Invalid sample request: %s", exc)
#         raise HTTPException(status_code=400, detail=str(exc)) from exc

#     logger.info("Created sample id=%s", item.id)
#     return item


@router.post("/leaves", response_model=SampleResponse, status_code=status.HTTP_201_CREATED)
def apply_leave(request: SampleRequest) -> SampleResponse:
    try:
        item=add_leave(request)
    except ValueError as exc:
        logger.info("Invalid sample request: %s", exc)
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    logger.info("Created sample id=%s", item.leaveId)
    return item