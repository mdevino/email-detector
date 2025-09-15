import logging
import re

from scheme import (
    ContentAnalysisHttpRequest,
    ContentAnalysisResponse,
    ContentsAnalysisResponse,
)

logger = logging.getLogger(__name__)

class Detector:
    def run(self, input: ContentAnalysisHttpRequest) -> ContentsAnalysisResponse:

        results = []
        for text in input.contents:
            sentence_results = []
            logger.debug(f"Text: {text}")
            for m in re.finditer('\\w+@[\\.\\w+]+\\w+', text):
                logger.debug(m)
                sentence_results.append(
                    ContentAnalysisResponse(
                        start=m.start(),
                        end=m.end(),
                        detection_type="email",
                        text=m.group(0),
                        detection="has_email",
                        score=1,
                        evidences=[],
                    )
                )
            results.append(sentence_results)
        return results
