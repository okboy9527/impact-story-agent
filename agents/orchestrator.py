from __future__ import annotations

from typing import Dict, List

from agents.extractor import ExtractorAgent
from agents.metric import MetricAgent
from agents.narrative import NarrativeAgent
from agents.verifier import VerifierAgent


class StoryOrchestrator:
    def __init__(self) -> None:
        self.extractor = ExtractorAgent()
        self.metric = MetricAgent()
        self.narrative = NarrativeAgent()
        self.verifier = VerifierAgent()

    def run(self, target: str, raw_notes: List[str]) -> Dict:
        extracted = self.extractor.run(raw_notes)
        metric_info = self.metric.run(extracted)
        narrative = self.narrative.run(target, extracted, metric_info)
        verification = self.verifier.run(narrative, metric_info)

        return {
            "input": {"target": target, "raw_notes": raw_notes},
            "extracted": extracted,
            "metrics": metric_info,
            "narrative": narrative,
            "verification": verification,
        }
