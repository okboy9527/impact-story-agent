from __future__ import annotations

from typing import Dict, List
from prompts.templates import RISKY_WORDS


class VerifierAgent:
    def run(self, narrative: Dict, metric_info: Dict) -> Dict:
        warnings: List[str] = []
        for key, value in narrative.items():
            if isinstance(value, str):
                for risky in RISKY_WORDS:
                    if risky in value:
                        warnings.append(f"发现可能夸大的词汇: {risky}")

        if metric_info.get("metric_suggestions"):
            warnings.extend(metric_info["metric_suggestions"])

        return {
            "warnings": warnings,
            "status": "needs_review" if warnings else "ready",
        }
