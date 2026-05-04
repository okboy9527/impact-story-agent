from agents.orchestrator import StoryOrchestrator


def test_pipeline_returns_expected_sections():
    raw_notes = [
        "我搭建了一个 AI Agent",
        "把准备时间从 2 小时降低到 15 分钟",
    ]
    result = StoryOrchestrator().run("application", raw_notes)
    assert "extracted" in result
    assert "metrics" in result
    assert "narrative" in result
    assert "verification" in result
    assert "concise_version" in result["narrative"]
