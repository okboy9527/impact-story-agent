from __future__ import annotations

from typing import Dict


class NarrativeAgent:
    def run(self, target: str, extracted: Dict, metric_info: Dict) -> Dict:
        systems = extracted.get("systems", [])
        actions = extracted.get("actions", [])
        outcomes = extracted.get("outcomes", [])
        metrics = metric_info.get("existing_metrics", [])
        fallback_problem = "过去材料准备和项目表达高度依赖人工整理，效率低且很难稳定输出高质量版本"
        flow = "系统先提取原始经历中的事实和成果，再识别可量化指标，随后生成多版本叙述，并在输出前做风险校验"

        concise = (
            f"我搭建了一个面向申请与成果包装场景的 AI Agent 系统，解决了{fallback_problem}。"
            f"该系统围绕事实提取、指标识别、叙述生成和风险校验四个环节运行，"
            f"能够把零散经历快速转成结构化、可提交的成果描述。"
        )

        evaluator = (
            f"我设计并实现了一个多 Agent 写作工作流，用于将零散的项目经历自动整理为可提交的成果材料。"
            f"系统会先从原始笔记中抽取项目背景、关键动作、系统组件和结果指标，"
            f"再判断哪些信息适合被量化、哪些内容需要人工补证，随后生成适配评审场景的完整叙述。"
            f"在核心逻辑上，这个工作流包含提取 Agent、量化 Agent、生成 Agent 和校验 Agent，"
            f"通过串行协作保证内容既完整又不夸大。"
            f"目前已能稳定输出申请版、技术版和简历版三类结果，尤其适合需要突出业务痛点、Agent 逻辑流和量化成果的申报场景。"
        )

        technical = {
            "target": target,
            "systems_detected": systems,
            "actions_detected": actions,
            "outcomes_detected": outcomes,
            "metrics_detected": metrics,
            "suggested_flow": flow,
        }

        return {
            "concise_version": concise,
            "evaluator_version": evaluator,
            "technical_version": technical,
        }
