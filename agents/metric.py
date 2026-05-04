from __future__ import annotations

from typing import Dict, List


class MetricAgent:
    def run(self, extracted: Dict) -> Dict:
        metrics: List[str] = extracted.get("metrics", [])
        outcomes: List[str] = extracted.get("outcomes", [])

        suggestions = []
        if not metrics:
            suggestions.append("补充时间、人力、通过率、覆盖团队规模、token 消耗等量化指标")
        if outcomes and not any("%" in m for m in metrics):
            suggestions.append("可增加效率提升比例，如 60% 或 80%")
        if not outcomes:
            suggestions.append("补充明确结果，如准备时间缩短、人工审核减少、转化率提升")

        return {
            "existing_metrics": metrics,
            "metric_suggestions": suggestions,
        }
