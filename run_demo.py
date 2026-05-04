from pprint import pprint

from agents.orchestrator import StoryOrchestrator

sample_notes = [
    "我搭建了一个给运营团队使用的 AI Agent 工作流",
    "系统接入飞书消息、日报数据和异常识别规则",
    "它会先抽取指标，再生成日报，再校验异常项",
    "把原来 2 小时的日报准备时间降低到 15 分钟",
    "覆盖 12 人团队的日常复盘流程",
]

if __name__ == "__main__":
    orchestrator = StoryOrchestrator()
    result = orchestrator.run("application", sample_notes)
    pprint(result)
