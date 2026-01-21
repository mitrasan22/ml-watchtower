# ml-watchtower 🏰

ml-watchtower is a **model-agnostic, agentic AI monitoring and governance control plane**.

It provides **autonomous oversight** for:

- Classical ML (tabular, time-series)
- Computer Vision
- NLP
- Large Language Models (LLMs)
- RAG / Agentic RAG
- Reinforcement Learning (RL, Advanced RL)

Unlike dashboard-based monitoring tools, ml-watchtower is designed as a **closed-loop control system** that can detect, reason, decide, act, verify, and learn.

---

## Why ml-watchtower?

Most ML monitoring systems stop at detection and alerting.  
ml-watchtower treats AI systems as **production control systems**, not static models.

```text
Signals → Reasoning → Decision → Action → Verification → Memory
```

This enables **autonomous AI governance**, not just observability.

---

## Core Design Principles

- **Model-agnostic**: works across ML, CV, LLMs, RAG, and RL
- **Provider-agnostic**: no dependency on OpenAI, Hugging Face, Ollama, Claude, or Gemini
- **Safe agentic design**: LLMs are advisory only
- **Closed-loop autonomy**: decisions can trigger corrective action
- **Library-first architecture**: notebooks and CLI are thin wrappers
- **Local and open-source friendly**

---

## High-Level Architecture

```text
Raw System Outputs  
→ Adapters  
→ Monitoring  
→ Signals  
→ Agents  
→ LangGraph  
→ Decisions  
→ MLOps  
→ Memory
```

---

## What ml-watchtower Is NOT

- A training framework
- A dashboard UI
- A model registry
- A vendor-specific tool

It is a **governance and control layer** that sits above models and pipelines.

---

## Key Components

### Adapters
Normalize raw system outputs (predictions, embeddings, rewards, logs) into a canonical monitoring context.

### Monitoring
Computes deterministic signals such as distribution drift, embedding drift, output instability, latency regressions, cost anomalies, and reward collapse (RL).

### Signals
Model-agnostic evidence objects with normalized severity scores.

### Agents
Deterministic reasoning units that interpret signals and produce explainable assessments.

### Graph (LangGraph)
A stateful control loop that sequences reasoning and enables conditional routing.

### Pipelines
Pure orchestration layers that wire components together.

### MLOps
Executes actions such as rollback, retrain, promote, and throttle. Includes MLflow registry support via abstraction.

### Memory
Persists past incidents so the system learns from experience.

### LLM
LLMs provide explanation and advisory reasoning only. Provider choice is entirely external to the library.

---

## Example Usage (Notebook)

```python
from ml_watchtower.core.state import WatchtowerState  
from ml_watchtower.adapters.llm_adapter import LLMAdapter  
from ml_watchtower.monitoring.llm_monitor import LLMMonitor  
from ml_watchtower.graph.graph_builder import build_watchtower_graph  
from ml_watchtower.pipelines.monitoring import run_monitoring_pipeline  
from ml_watchtower.pipelines.evaluation import run_evaluation_pipeline  

state = WatchtowerState(run_id="run_001", model_id="llm_v1", model_type="llm")

state = run_monitoring_pipeline(
    state,
    adapter=LLMAdapter(),
    monitors=[LLMMonitor()],
    raw_inputs=raw_inputs,
)

graph = build_watchtower_graph()
state = run_evaluation_pipeline(state, graph.invoke)

print(state.decision, state.action)
```

---

## Why This Project Is Different

Most monitoring tools stop at detection.

ml-watchtower reasons about impact, decides corrective action, executes remediation, validates recovery, and remembers outcomes.

This makes it suitable for **autonomous AI systems**, not passive dashboards.

---

## Intended Audience

- MLOps engineers
- AI platform engineers
- Teams operating LLMs, RAG, or RL systems

---

## License

MIT License.

## Authors

- Santanu Mitra
