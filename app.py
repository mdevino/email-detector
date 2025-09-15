# Standard
import logging
from contextlib import asynccontextmanager

# Third Party
from fastapi import FastAPI

# Local
from detector import Detector
from scheme import (
    ContentAnalysisHttpRequest,
    ContentsAnalysisResponse,
    Error,
)

logger = logging.getLogger()
detector_objects = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    detector_objects["detector"] = Detector()
    yield

    detector_objects.clear()


app = FastAPI(lifespan=lifespan, dependencies=[])


@app.post(
    "/api/v1/text/contents",
    response_model=ContentsAnalysisResponse,
    description="""Detectors that work on content text, be it user prompt or generated text. \
                    Generally classification type detectors qualify for this. <br>""",
    responses={
        404: {"model": Error, "description": "Resource Not Found"},
        422: {"model": Error, "description": "Validation Error"},
    },
)
async def handler(
    request: ContentAnalysisHttpRequest,
):
    try:
        result = detector_objects['detector'].run(request)
    except Exception as e:
        logger.error("Detector failed: {}".format(e))

    return ContentsAnalysisResponse(root=result)
