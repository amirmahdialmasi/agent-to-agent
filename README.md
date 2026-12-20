# AI Coding Orchestrator

A web-based AI software development orchestration platform powered by OpenCode.

## 1. Project Overview

AI Coding Orchestrator is a platform that transforms user prompts into structured software development tasks and delegates their implementation to OpenCode.

The platform is designed to manage the complete software development lifecycle, from initial requirements analysis to implementation, testing, debugging, and final delivery.

The user provides a natural-language prompt. The system analyzes and organizes it, creates an execution plan, sends the prepared instructions to OpenCode, monitors the development process, and delivers the resulting project.

OpenCode is the actual coding engine. The Python backend is responsible for orchestration, coordination, state management, and communication.

## 2. Technology Stack

### Backend
- Python 3.12+
- FastAPI
- Pydantic
- HTTPX
- AsyncIO

### Frontend
- React
- TypeScript
- Vite
- Tailwind CSS
- shadcn/ui

### Communication
- REST API
- Server-Sent Events (SSE) or WebSocket
- OpenCode HTTP API

### Storage
- SQLite for application metadata and execution history.
- File system for project files and generated artifacts.

## 3. Core Architecture

The platform consists of four main components:

1. Frontend: User interface and execution monitoring.
2. Python Orchestrator: Prompt processing, planning, workflow management, and coordination.
3. OpenCode Client: Communication with the OpenCode server.
4. OpenCode Engine: Actual AI-powered coding, file operations, and tool execution.

The frontend must never communicate directly with OpenCode.

All OpenCode communication must pass through the Python backend.

## 4. Main Development Workflow

The application must support the following lifecycle:

### Stage 1: Prompt Input

Accept a natural-language software development request from the user.

The user should be able to specify:
- Project description.
- Preferred technologies.
- Project directory.
- Additional constraints.
- Expected deliverables.

### Stage 2: Prompt Organization

Analyze and structure the user's request.

Extract:
- Functional requirements.
- Technical requirements.
- Technology stack.
- Constraints.
- Expected outputs.
- Potential ambiguities.

Produce a structured specification.

Do not silently invent important requirements.

If essential information is missing, request clarification from the user.

### Stage 3: Task Planning

Convert the structured specification into an actionable development plan.

The plan should contain:
- Development milestones.
- Individual tasks.
- Task dependencies.
- Expected outputs.
- Verification criteria.

Allow the user to review and approve the plan before execution.

### Stage 4: OpenCode Execution

Send the approved development instructions to OpenCode.

The initial preferred model is `hy4-flash-free`.

Important:
- Verify the exact provider and model identifier.
- Verify model availability through OpenCode.
- Do not assume that the model name is an Agent name.
- Allow model configuration to be changed later.
- Preserve the development context across execution steps.

OpenCode is responsible for actual coding operations.

The orchestrator must not implement a separate LLM coding engine.

### Stage 5: Implementation

OpenCode performs the planned development tasks.

The system must:
- Track task progress.
- Preserve execution context.
- Monitor OpenCode events.
- Display meaningful progress updates.
- Capture tool activity and errors.
- Support interrupted and resumed workflows where possible.

### Stage 6: Build and Testing

OpenCode must perform appropriate project verification.

Depending on the target project, this may include:
- Installing required dependencies.
- Running build commands.
- Running automated tests.
- Checking application startup.
- Verifying important functionality.

Use project-specific verification commands rather than assuming every project uses the same commands.

### Stage 7: Debugging

When errors are detected:
1. Capture the error information.
2. Identify the affected task.
3. Send relevant context back to OpenCode.
4. Allow OpenCode to investigate and fix the issue.
5. Rerun the relevant verification steps.

Avoid infinite debugging loops.

Use configurable retry limits and report unresolved issues.

### Stage 8: Final Review and Delivery

After implementation and verification, produce a final report containing:

- Project summary.
- Files created and modified.
- Features implemented.
- Build results.
- Test results.
- Debugging history.
- Remaining issues.
- Final project location.

Do not report successful tests or builds unless they were actually executed and passed.

## 5. Execution Modes

Support three primary workflow modes:

### Planning Mode
Analyze the prompt and prepare an implementation plan without modifying project files.

### Building Mode
Execute the approved development plan through OpenCode.

### Debugging Mode
Investigate failures, apply fixes, and rerun verification.

The user must be able to monitor the current mode and execution status.

## 6. Backend Architecture

Suggested structure:

backend/
- app/
  - main.py
  - config.py
  - api/
    - routes/
  - orchestrator/
    - workflow_manager.py
    - prompt_organizer.py
    - task_planner.py
    - execution_manager.py
    - delivery_manager.py
  - clients/
    - opencode_client.py
  - services/
    - session_service.py
    - project_service.py
    - model_service.py
    - event_service.py
  - schemas/
  - core/
  - database/
- tests/
- requirements.txt

### Backend Responsibilities

`prompt_organizer.py`
- Analyze user prompts.
- Extract requirements.
- Generate structured specifications.
- Identify missing information.

`task_planner.py`
- Generate milestones.
- Create development tasks.
- Define dependencies and verification criteria.

`workflow_manager.py`
- Manage workflow lifecycle.
- Control execution stages.
- Maintain workflow state.

`execution_manager.py`
- Dispatch approved tasks to OpenCode.
- Monitor execution.
- Coordinate build, testing, and debugging.

`opencode_client.py`
- Handle OpenCode server communication.
- Manage sessions.
- Submit prompts.
- Retrieve messages.
- Consume events.
- Handle connection errors.

`delivery_manager.py`
- Collect execution results.
- Generate final reports.
- Identify remaining issues.

## 7. Frontend Architecture

Suggested structure:

frontend/
- src/
  - components/
  - pages/
  - layouts/
  - features/
    - prompt/
    - planning/
    - execution/
    - debugging/
    - delivery/
  - hooks/
  - services/
  - types/
  - lib/
  - App.tsx
  - main.tsx

### Main Pages

1. Dashboard
2. New Development Task
3. Prompt Organization
4. Implementation Plan
5. Live Execution
6. Debugging History
7. Delivery Report
8. Settings

### UI Requirements

- Modern professional interface.
- Dark theme by default.
- Responsive layout.
- Sidebar navigation.
- Clear workflow status indicators.
- Live execution updates.
- Readable logs and error messages.
- Markdown and code rendering.
- Accessible components.

Use shadcn/ui components consistently.

## 8. OpenCode Integration

Use OpenCode's documented HTTP API.

The installed OpenCode version is initially expected to be v2.6.6.

Verify the actual API behavior before implementation.

Required integration capabilities:

- Server connection and health checks.
- Session creation and management.
- Message submission.
- Message retrieval.
- Event monitoring.
- Streaming support.
- Model selection.
- Agent selection where supported.
- Permission and approval handling.

Do not invent API endpoints or response schemas.

Keep the OpenCode client independent from orchestration logic.

The system must support reconnecting to an existing OpenCode server.

## 9. Security and Reliability

- Never expose credentials to the frontend.
- Never store API keys in source code.
- Validate all backend inputs.
- Restrict project access to explicitly approved workspaces.
- Do not execute arbitrary frontend-provided shell commands.
- Require approval for destructive or sensitive operations.
- Apply request timeouts.
- Handle network interruptions.
- Prevent accidental duplicate task execution.
- Maintain execution logs.
- Protect project files from unauthorized access.

## 10. Workflow State Management

Every development workflow should have a persistent state.

Suggested states:

- CREATED
- ANALYZING
- WAITING_FOR_CLARIFICATION
- PLANNING
- WAITING_FOR_APPROVAL
- BUILDING
- TESTING
- DEBUGGING
- COMPLETED
- FAILED
- CANCELLED

Store workflow state and execution history in SQLite.

The frontend should receive state updates without repeatedly polling unnecessarily.

## 11. Development Milestones

### M1 — Foundation
- Initialize FastAPI backend.
- Initialize React frontend.
- Configure TypeScript and Tailwind CSS.
- Integrate shadcn/ui.
- Establish backend/frontend communication.
- Implement health endpoints.
- Configure application settings.
- Establish database infrastructure.

### M2 — OpenCode Integration
- Implement OpenCode HTTP client.
- Connect to OpenCode v2.6.6.
- Verify server health.
- Implement session management.
- Retrieve models and providers.
- Verify the availability of `hy4-flash-free`.
- Implement event consumption.

### M3 — Prompt Organization
- Implement prompt input.
- Extract requirements.
- Generate structured specifications.
- Identify ambiguities.
- Support clarification requests.
- Display organized prompts.

### M4 — Task Planning
- Generate milestones.
- Generate actionable tasks.
- Define task dependencies.
- Display implementation plans.
- Implement user plan approval.

### M5 — Execution Engine
- Submit approved tasks to OpenCode.
- Manage execution sessions.
- Track task progress.
- Stream execution events.
- Support cancellation and interruption handling.

### M6 — Build, Testing, and Debugging
- Implement verification workflows.
- Capture build and test results.
- Detect execution failures.
- Coordinate debugging through OpenCode.
- Implement configurable retry limits.

### M7 — Delivery System
- Collect generated project information.
- Generate final reports.
- Display test and build results.
- Show unresolved issues.
- Provide project locations and deliverables.

### M8 — UI Completion and Stabilization
- Complete all frontend pages.
- Improve responsiveness.
- Add workflow history.
- Improve error handling.
- Perform integration testing.
- Verify complete end-to-end workflows.

## 12. Development Rules

1. Read this README completely before implementation.
2. Inspect the repository before modifying files.
3. Follow milestone-based development.
4. Implement only the currently approved milestone.
5. Never invent OpenCode API endpoints.
6. Verify model and provider identifiers.
7. Keep orchestration logic independent of OpenCode communication.
8. Use asynchronous operations where appropriate.
9. Write maintainable and typed code.
10. Add tests for important functionality.
11. Do not silently ignore failures.
12. Never claim successful verification without executing it.
13. Document implementation decisions.
14. Preserve existing functionality.
15. Do not introduce unnecessary dependencies.

## 13. Definition of Done

A milestone is complete only when:

- All planned tasks are implemented.
- Relevant tests have been executed.
- Tests pass or remaining failures are documented.
- Integration behavior is verified.
- No known critical issues remain.
- Implementation results are documented.

## Final Project Goal

Build a reliable AI Coding Orchestrator that transforms natural-language software development requests into structured plans, delegates coding to OpenCode, manages the build and debugging lifecycle, and delivers verified software projects to users.