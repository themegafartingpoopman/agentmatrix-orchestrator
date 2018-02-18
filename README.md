# agentmatrix-orchestrator

A comprehensive framework for autonomous agent orchestration, validated data pipelines, and runtime state management across diverse service provider environments.

AgentMatrix Orchestrator provides the foundational architecture necessary to manage complex workflows, track agent execution states, ensure data integrity through validated pipelines, and manage interactions with disparate external services.

## Features

### Agent Orchestration and Management
*   **Agent State Management:** Robust tracking of agent lifecycle and runtime state through the `Tick Engine` and centralized memory logging.
*   **Agent Modeling:** Definitions and management of multiple distinct agent user models and behaviors.
*   **Agent Guides and Registry:** System-provided guidance structures and a registry for agents to ensure coordinated operation.

### Data & Pipeline Validation
*   **Validated Data Pipelines:** Architecture to define, execute, and verify structured data flows from various sources.
*   **Service Discovery:** Mechanisms for identifying and dynamically interfacing with diverse service providers using layered transport capabilities.
*   **Statistical Utilities:** Mathematical and set operations (using libraries like SymPy) available for complex data analysis within the pipeline.

### Communication & Integration
*   **Extensive Network Handling:** Multi-client capabilities, including WebSocket and ASGI support, for real-time communication with remote services.
*   **Multi-Provider Integration:** Plug-in architecture to abstract and integrate results from multiple external LLM/service APIs (e.g., Anthropic providers) and discovery services.

### Runtime State and Observability
*   **Centralized Event Bus:** A core event bus facilitates seamless, decoupled communication and state updates across all core components.
*   **Persistence Layer:** Dedicated methods for persisting runtime state, configuration, and credentials across system boundaries.
*   **Metrics and Logging:** Comprehensive system for recording operational metrics (`metrics_recorder`) and internal memory logging to ensure full observability of system execution paths.

## Setup

The environment is Python-based and utilizes standard tooling for dependencies.

### Prerequisites
*   Python 3.x

### Installation
Clone the repository and create a virtual environment:

```bash
git clone https://github.com/themegafartingpoopman/agentmatrix-orchestrator.git
cd agentmatrix-orchestrator
python -m venv venv
source venv/bin/activate
pip install -r pyproject.toml
```

### Configuration
The system relies on layered configuration files to define service details, provider endpoints, and system settings:

*   `supabase_config.toml`: Configuration for data persistence and infrastructure access.
*   `module_config.toml`: Settings for specific operational modules and agent execution environments.
*   `woodglue_config.py`: High-level configuration for flow governance and quality checks.

### Running the Orchestrator
The primary execution relies on the run gates mechanism and the Docker runner provided:

```bash
# Setup environment details (based on e.g., run_gates.py)
python src/run_gates.py

# Execute the orchestration flow
python src/docker_runner.py
```

## Architecture Overview

The system operates on a core service layer interconnected by an Event Bus and powered by dynamic service routing.

**Core Components:**
*   **Data Plane:** Handled by `data_pipeline.py` and specialized data extractors using `oss_backend.py`.
*   **Agent Layer:** Managed by `game_state_manager.py` and agent definitions based on `user_models.py`.
*   **Network Layer:** Provides service connectivity through providers utilizing modules like `service_discovery_transport.py` and `mcp_multi_client.py`.
*   **Orchestration Core:** The central nervous system managing state via `tick_engine.py` and `event_bus.py`, with persistence handled by `token_persistence.py`.