from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class ExtractedFacts:
    systems: List[str]
    actions: List[str]
    outcomes: List[str]
    metrics: List[str]
    role_hints: List[str]


class ExtractorAgent:
    KEY_SYSTEMS = ["Agent", "AI", "LLM", "飞书", "Slack", "CRM", "数据报表", "知识库", "工作流", "RAG"]
    ACTION_HINTS = ["搭建", "设计", "接入", "生成", "分析", "识别", "审核", "优化", "编排", "校验"]
    ROLE_HINTS = ["我", "负责", "主导", "独立", "团队", "协作"]

    def run(self, raw_notes: List[str]) -> Dict:
        systems, actions, outcomes, metrics, role_hints = [], [], [], [], []
        for note in raw_notes:
            if any(k in note for k in self.KEY_SYSTEMS):
                systems.append(note)
            if any(k in note for k in self.ACTION_HINTS):
                actions.append(note)
            if any(token in note for token in ["提升", "降低", "缩短", "减少", "覆盖", "节省"]):
                outcomes.append(note)
            if any(ch.isdigit() for ch in note):
                metrics.append(note)
            if any(k in note for k in self.ROLE_HINTS):
                role_hints.append(note)

        return ExtractedFacts(
            systems=systems,
            actions=actions,
            outcomes=outcomes,
            metrics=metrics,
            role_hints=role_hints,
        ).__dict__
