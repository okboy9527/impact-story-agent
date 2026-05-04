# Impact Story Agent

一个面向申请材料、项目申报和晋升材料的多 Agent 写作系统。

它解决的核心问题是：很多人做过真实项目，但不会把“业务痛点、Agent 逻辑、量化结果”写成一段有说服力的成果描述。这个项目把原始经历整理成结构化事实，再自动生成可提交版本，并进行风险校验，避免空话、夸大和逻辑断裂。

## 适合什么场景

- 海外项目申请 / 创业项目申请
- 奖学金、竞赛、孵化器申报
- 简历项目经历增强
- 述职、晋升、年度总结

## 系统设计

该项目包含 4 个核心 Agent：

1. **ExtractorAgent**：提取原始经历中的事实、角色、动作、系统、结果。
2. **MetricAgent**：把模糊描述转为可量化结果建议，并标记缺失项。
3. **NarrativeAgent**：根据目标场景输出 3 个版本（简洁版、评审版、技术版）。
4. **VerifierAgent**：检查是否存在夸大表述、无证据指标、逻辑断裂。

## 核心流程

```text
Raw Notes
  -> ExtractorAgent
  -> MetricAgent
  -> NarrativeAgent
  -> VerifierAgent
  -> Final JSON / Markdown
```

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_demo.py
```

启动 API：

```bash
uvicorn app:app --reload
```

然后访问：

- GET `/health`
- POST `/generate`

## 示例输入

```json
{
  "target": "application",
  "raw_notes": [
    "我做了一个帮助运营团队生成日报的AI工作流",
    "接入了飞书消息、数据报表和异常检测逻辑",
    "把日报准备时间从2小时降低到15分钟",
    "团队规模大约12人"
  ]
}
```

## 示例输出方向

- 自动整理核心痛点
- 自动补全 Agent 流程表达
- 输出可直接用于申请表的成果段落
- 给出缺失指标提醒

## 仓库结构

```text
impact-story-agent/
├── app.py
├── run_demo.py
├── requirements.txt
├── agents/
│   ├── orchestrator.py
│   ├── extractor.py
│   ├── metric.py
│   ├── narrative.py
│   └── verifier.py
├── prompts/
│   └── templates.py
├── data/
│   └── sample_input.json
└── tests/
    └── test_pipeline.py
```

## GitHub 上传建议

1. 新建仓库 `impact-story-agent`
2. 上传全部文件
3. 在 README 第一屏写清楚：痛点、Agent 架构、结果输出
4. 后续可接 OpenAI / Anthropic / Gemini API，把规则版 Agent 升级成真实 LLM Agent

## 后续增强

- 接入真实 LLM API
- 增加 Web 前端
- 增加评审标准模板（YC / 奖学金 / 求职 / 内推）
- 支持 token 消耗统计和版本对比
