# BACKEND IMPLEMENTATION PROMPT

## System: Multi-Agent Radiology Pre-Screening System — Backend

You are building the complete Python backend for a **Multi-Agent Radiology Pre-Screening System** that uses **MedGemma** (a medical-domain LLM from Google/HuggingFace) to triage radiology reports. The system has 4 specialized AI agents orchestrated in a pipeline, a FastAPI server, PostgreSQL database, Redis cache, and WebSocket real-time updates.

---

## PROJECT STRUCTURE

Create the following directory structure:

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI app entry point
│   ├── config.py                  # Settings & env config (pydantic-settings)
│   ├── dependencies.py            # Shared FastAPI dependencies
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── router.py              # Root router aggregating all sub-routers
│   │   ├── reports.py             # /api/reports endpoints
│   │   ├── queue.py               # /api/queue endpoints
│   │   ├── analytics.py           # /api/analytics endpoints
│   │   ├── auth.py                # /api/auth endpoints
│   │   └── websocket.py           # WebSocket endpoint for real-time updates
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── orchestrator.py        # Agent orchestrator (LangGraph state machine)
│   │   ├── base_agent.py          # Abstract base agent class
│   │   ├── report_analyzer.py     # Agent 1: Report Analyzer
│   │   ├── critical_extractor.py  # Agent 2: Critical Finding Extractor
│   │   ├── priority_ranker.py     # Agent 3: Priority Ranker
│   │   ├── patient_summary.py     # Agent 4: Patient Summary Generator
│   │   └── prompts.py             # All MedGemma prompt templates
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── database.py            # SQLAlchemy models (ORM)
│   │   └── schemas.py             # Pydantic schemas (request/response)
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── medgemma_service.py    # MedGemma model client (HF Inference API)
│   │   ├── report_service.py      # Business logic for reports
│   │   ├── queue_service.py       # Priority queue management
│   │   ├── analytics_service.py   # Analytics aggregation
│   │   └── notification_service.py# WebSocket broadcast service
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── session.py             # SQLAlchemy async session factory
│   │   ├── migrations/            # Alembic migrations directory
│   │   └── seed.py                # Seed data (sample radiology reports)
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logger.py              # Structured logging setup
│       └── medical_codes.py       # ICD-10 code mappings
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_agents.py
│   ├── test_api.py
│   └── test_orchestrator.py
│
├── data/
│   └── sample_reports.json        # 20-30 sample radiology reports for demo
│
├── alembic.ini
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## DEPENDENCIES (pyproject.toml)

```toml
[project]
name = "radiology-prescreening-backend"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.115.0",
    "uvicorn[standard]>=0.30.0",
    "pydantic>=2.9.0",
    "pydantic-settings>=2.5.0",
    "sqlalchemy[asyncio]>=2.0.35",
    "asyncpg>=0.30.0",
    "alembic>=1.13.0",
    "redis>=5.1.0",
    "httpx>=0.27.0",
    "huggingface-hub>=0.25.0",
    "langgraph>=0.2.0",
    "python-multipart>=0.0.9",
    "python-jose[cryptography]>=3.3.0",
    "passlib[bcrypt]>=1.7.4",
    "websockets>=13.0",
    "structlog>=24.4.0",
    "tenacity>=9.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.24.0",
    "httpx>=0.27.0",
    "ruff>=0.6.0",
]
```

---

## IMPLEMENTATION DETAILS

### 1. `app/config.py` — Configuration

Use `pydantic-settings` with `.env` file support:

```python
class Settings(BaseSettings):
    # App
    APP_NAME: str = "Radiology Pre-Screening API"
    DEBUG: bool = False
    API_PREFIX: str = "/api"

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/radiology"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # MedGemma / HuggingFace
    HF_API_TOKEN: str  # Required — HuggingFace API token
    MEDGEMMA_MODEL_ID: str = "google/medgemma-27b-text-it"  # or the appropriate model
    MEDGEMMA_API_URL: str = "https://api-inference.huggingface.co/models/"

    # Auth
    SECRET_KEY: str = "change-me-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Agent Config
    AGENT_MAX_RETRIES: int = 3
    AGENT_TIMEOUT_SECONDS: int = 60

    model_config = SettingsConfigDict(env_file=".env")
```

---

### 2. `app/models/database.py` — SQLAlchemy ORM Models

Implement these tables using SQLAlchemy 2.0 declarative style with `mapped_column`:

```sql
-- EXACT SCHEMA TO IMPLEMENT:

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    role VARCHAR(50) DEFAULT 'doctor',  -- 'doctor', 'radiologist', 'admin'
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id VARCHAR(100) NOT NULL,
    patient_name VARCHAR(255),
    patient_age INTEGER,
    uploaded_at TIMESTAMPTZ DEFAULT NOW(),
    modality VARCHAR(20),           -- CT, MRI, XR, US
    body_region VARCHAR(50),        -- chest, abdomen, head, spine
    raw_text TEXT NOT NULL,
    status VARCHAR(30) DEFAULT 'received',  -- received, analyzing, extracting, prioritizing, summarizing, complete, error
    uploaded_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE agent_results (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID REFERENCES reports(id) ON DELETE CASCADE,
    agent_name VARCHAR(50) NOT NULL,  -- 'report_analyzer', 'critical_extractor', 'priority_ranker', 'patient_summary'
    output_json JSONB NOT NULL,
    processing_time_ms INTEGER,
    model_tokens_used INTEGER,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE critical_findings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID REFERENCES reports(id) ON DELETE CASCADE,
    finding_text TEXT NOT NULL,
    category VARCHAR(10) NOT NULL,    -- 'red', 'orange', 'yellow', 'green'
    confidence FLOAT NOT NULL,
    evidence TEXT,
    icd_code VARCHAR(20),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE priority_queue (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID UNIQUE REFERENCES reports(id) ON DELETE CASCADE,
    priority_score INTEGER NOT NULL,  -- 0-100
    tier VARCHAR(20) NOT NULL,        -- 'STAT', 'Urgent', 'Routine'
    recommended_action TEXT,
    reasoning TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    reviewed_at TIMESTAMPTZ,
    reviewed_by UUID REFERENCES users(id)
);

CREATE TABLE patient_summaries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID UNIQUE REFERENCES reports(id) ON DELETE CASCADE,
    what_was_found TEXT,
    what_it_means TEXT,
    next_steps TEXT,
    questions_to_ask JSONB,          -- array of strings
    doctor_talking_points JSONB,     -- array of strings
    readability_score FLOAT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE processing_metrics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID REFERENCES reports(id) ON DELETE CASCADE,
    total_time_ms INTEGER,
    agent1_time_ms INTEGER,
    agent2_time_ms INTEGER,
    agent3_time_ms INTEGER,
    agent4_time_ms INTEGER,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

### 3. `app/models/schemas.py` — Pydantic Schemas

Define request/response models:

```python
# --- Request Schemas ---
class ReportCreate(BaseModel):
    patient_id: str
    patient_name: str | None = None
    patient_age: int | None = None
    modality: Literal["CT", "MRI", "XR", "US"] | None = None
    body_region: str | None = None
    raw_text: str  # The radiology report text

class ReportProcessRequest(BaseModel):
    report_id: UUID

# --- Response Schemas ---
class CriticalFindingOut(BaseModel):
    finding: str
    category: Literal["red", "orange", "yellow", "green"]
    confidence: float
    evidence: str | None
    icd_code: str | None

class PriorityOut(BaseModel):
    priority_score: int
    tier: Literal["STAT", "Urgent", "Routine"]
    recommended_action: str
    reasoning: str

class PatientSummaryOut(BaseModel):
    what_was_found: str
    what_it_means: str
    next_steps: str
    questions_to_ask: list[str]
    doctor_talking_points: list[str]
    readability_score: float | None

class ReportOut(BaseModel):
    id: UUID
    patient_id: str
    patient_name: str | None
    patient_age: int | None
    modality: str | None
    body_region: str | None
    status: str
    created_at: datetime
    critical_findings: list[CriticalFindingOut] | None = None
    priority: PriorityOut | None = None
    patient_summary: PatientSummaryOut | None = None

class AgentStepUpdate(BaseModel):
    """Sent over WebSocket to update frontend on agent progress"""
    report_id: str
    agent_name: str
    status: Literal["started", "completed", "error"]
    processing_time_ms: int | None = None
    result_preview: dict | None = None

class QueueItem(BaseModel):
    report_id: UUID
    patient_id: str
    patient_name: str | None
    priority_score: int
    tier: str
    category: str    # highest severity color
    modality: str | None
    time_in_queue: int  # seconds
    status: str

class AnalyticsDashboard(BaseModel):
    total_reports_today: int
    reports_by_tier: dict[str, int]          # {"STAT": 5, "Urgent": 12, "Routine": 30}
    avg_processing_time_ms: float
    critical_findings_count: int
    reports_by_modality: dict[str, int]      # {"CT": 20, "MRI": 15, ...}
    reports_by_hour: list[dict]              # [{hour: 0, count: 3}, ...]
    agent_performance: dict[str, float]      # avg time per agent
```

---

### 4. `app/agents/prompts.py` — MedGemma Prompt Templates

Create carefully engineered medical prompts. Each prompt must:
- Start with a system role establishing MedGemma as a medical specialist
- Provide clear structured output format (JSON)
- Include chain-of-thought reasoning
- Handle edge cases (incomplete reports, ambiguous findings)

```python
REPORT_ANALYZER_PROMPT = """
You are an expert radiologist assistant. Analyze the following radiology report and extract structured information.

RADIOLOGY REPORT:
{report_text}

Extract the following in JSON format:
{{
  "patient_id": "extracted or 'unknown'",
  "modality": "CT | MRI | XR | US | OTHER",
  "body_region": "chest | abdomen | head | spine | pelvis | extremity | other",
  "protocol": "description of imaging protocol if mentioned",
  "findings": [
    {{
      "description": "finding description",
      "location": "anatomical location",
      "severity": "normal | mild | moderate | severe"
    }}
  ],
  "impressions": "overall impression text",
  "quality_notes": "any notes on report completeness or quality"
}}

Be thorough. Extract ALL findings mentioned, even incidental ones. Use exact medical terminology from the report.
"""

CRITICAL_EXTRACTOR_PROMPT = """
You are a critical care radiology specialist. Your job is to identify time-sensitive and life-threatening findings from a radiology analysis.

STRUCTURED ANALYSIS:
{agent1_output}

ORIGINAL REPORT:
{report_text}

Classify each finding against these critical categories:

RED (Immediately Life-Threatening):
- Pulmonary embolism, Aortic dissection, Ruptured aneurysm
- Acute stroke, Tension pneumothorax, Massive hemorrhage
- Cardiac tamponade, Spinal cord compression

ORANGE (Urgent - hours):
- Pneumonia with sepsis indicators, Bowel obstruction
- Appendicitis, Large DVT, Unstable fractures
- Intracranial mass with midline shift

YELLOW (Semi-Urgent - days):
- Suspicious masses/nodules needing follow-up
- Moderate fractures, Non-critical pleural effusion
- Lymphadenopathy

GREEN (Routine):
- Degenerative changes, Small benign-appearing lesions
- Normal variants, Stable chronic findings

Return JSON:
{{
  "critical_findings": [
    {{
      "finding": "description",
      "category": "red | orange | yellow | green",
      "confidence": 0.0 to 1.0,
      "evidence": "exact quote from report supporting this classification",
      "icd_code": "relevant ICD-10 code",
      "time_sensitivity": "minutes | hours | days | weeks"
    }}
  ],
  "flags": {{
    "requires_immediate_attention": true/false,
    "requires_specialist_consult": true/false,
    "specialist_type": "type if applicable"
  }},
  "reasoning": "step-by-step explanation of your classification logic"
}}

IMPORTANT: Err on the side of caution. If uncertain, classify UP (more urgent). A missed critical finding is far worse than a false alarm.
"""

PRIORITY_RANKER_PROMPT = """
You are a clinical prioritization specialist. Calculate an urgency priority score for this case.

CRITICAL FINDINGS:
{agent2_output}

PATIENT CONTEXT:
- Age: {patient_age}
- Modality: {modality}
- Body Region: {body_region}

SCORING FRAMEWORK:
Priority Score = (Severity × 40) + (Confidence × 20) + (Clinical Context × 20) + (Time Sensitivity × 20)
Range: 0-100

Severity scale: RED=10, ORANGE=7, YELLOW=4, GREEN=1 (use highest finding)
Confidence: Use average confidence of critical findings × 10
Clinical Context: Age risk (elderly/pediatric=10, adult=5), comorbidity indicators
Time Sensitivity: minutes=10, hours=7, days=4, weeks=1

Return JSON:
{{
  "priority_score": integer 0-100,
  "priority_tier": "STAT | Urgent | Routine",
  "recommended_action": "specific clinical action to take",
  "estimated_review_time": "suggested time in minutes for radiologist review",
  "reasoning": "detailed explanation of how score was calculated",
  "escalation_path": "who should be notified and how"
}}

Tier thresholds: STAT >= 70, Urgent 40-69, Routine < 40
"""

PATIENT_SUMMARY_PROMPT = """
You are a patient communication specialist. Create a clear, compassionate, patient-friendly summary of radiology findings.

MEDICAL FINDINGS:
{agent2_output}

PRIORITY INFORMATION:
{agent3_output}

Write at a 6th-grade reading level. Avoid medical jargon. Be honest but not alarming.

Return JSON:
{{
  "what_was_found": "2-3 sentence plain language description of findings",
  "what_it_means": "2-3 sentence explanation of significance",
  "next_steps": "2-3 specific actionable steps for the patient",
  "questions_to_ask": ["list of 3-5 questions patient should ask their doctor"],
  "doctor_talking_points": ["key points for the doctor to discuss with patient"],
  "readability_score": estimated Flesch-Kincaid grade level as float
}}

RULES:
- Never say "you have cancer" or make definitive diagnoses
- Use phrases like "the scan showed..." or "your doctor will discuss..."
- Be empathetic and reassuring where appropriate
- Always emphasize that a doctor will explain the full results
"""
```

---

### 5. `app/services/medgemma_service.py` — MedGemma Client

Implement the model service using the **HuggingFace Inference API** (httpx async client):

```python
class MedGemmaService:
    """Async client for MedGemma via HuggingFace Inference API."""

    def __init__(self, settings: Settings):
        self.api_url = f"{settings.MEDGEMMA_API_URL}{settings.MEDGEMMA_MODEL_ID}"
        self.headers = {"Authorization": f"Bearer {settings.HF_API_TOKEN}"}
        self.client = httpx.AsyncClient(timeout=settings.AGENT_TIMEOUT_SECONDS)

    async def generate(self, prompt: str, max_tokens: int = 2048, temperature: float = 0.1) -> str:
        """Send prompt to MedGemma and return the generated text."""
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": max_tokens,
                "temperature": temperature,
                "return_full_text": False,
                "do_sample": temperature > 0,
            }
        }
        response = await self.client.post(self.api_url, json=payload, headers=self.headers)
        response.raise_for_status()
        result = response.json()
        return result[0]["generated_text"]

    async def generate_json(self, prompt: str, max_tokens: int = 2048) -> dict:
        """Generate and parse JSON response from MedGemma. Includes retry/parsing logic."""
        raw = await self.generate(prompt, max_tokens, temperature=0.05)
        # Extract JSON from response (handle markdown code blocks, etc.)
        return self._parse_json_response(raw)

    def _parse_json_response(self, text: str) -> dict:
        """Robustly extract JSON from LLM output."""
        # Try direct parse, then regex for ```json blocks, then brace matching
        ...
```

**IMPORTANT IMPLEMENTATION NOTE**: The `_parse_json_response` method must be robust. LLMs sometimes wrap JSON in markdown code blocks or add text before/after. Implement:
1. Try `json.loads(text)` directly
2. Try regex to extract `\`\`\`json\n(.*?)\`\`\`` 
3. Try finding first `{` and last `}` and parsing between them
4. If all fail, raise a clear error for retry logic

---

### 6. `app/agents/base_agent.py` — Abstract Base Agent

```python
from abc import ABC, abstractmethod
from tenacity import retry, stop_after_attempt, wait_exponential

class BaseAgent(ABC):
    """Abstract base for all radiology agents."""

    def __init__(self, medgemma: MedGemmaService, name: str):
        self.medgemma = medgemma
        self.name = name

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
    async def run(self, **kwargs) -> dict:
        """Execute agent with retry logic. Returns structured output dict."""
        start = time.monotonic()
        prompt = self.build_prompt(**kwargs)
        result = await self.medgemma.generate_json(prompt)
        validated = self.validate_output(result)
        elapsed_ms = int((time.monotonic() - start) * 1000)
        return {
            "agent_name": self.name,
            "output": validated,
            "processing_time_ms": elapsed_ms
        }

    @abstractmethod
    def build_prompt(self, **kwargs) -> str:
        """Build the prompt string for this agent."""
        ...

    @abstractmethod
    def validate_output(self, raw: dict) -> dict:
        """Validate and normalize the agent's output."""
        ...
```

---

### 7. `app/agents/report_analyzer.py`, `critical_extractor.py`, `priority_ranker.py`, `patient_summary.py`

Each agent class extends `BaseAgent` and implements `build_prompt()` and `validate_output()`.

**Agent 1 (ReportAnalyzer):**
- Input: `report_text: str`
- Uses `REPORT_ANALYZER_PROMPT` template
- Validates: modality must be one of [CT, MRI, XR, US, OTHER], findings must be a list

**Agent 2 (CriticalExtractor):**
- Input: `agent1_output: dict, report_text: str`
- Uses `CRITICAL_EXTRACTOR_PROMPT` template
- Validates: each finding must have category in [red, orange, yellow, green], confidence 0-1

**Agent 3 (PriorityRanker):**
- Input: `agent2_output: dict, patient_age: int | None, modality: str, body_region: str`
- Uses `PRIORITY_RANKER_PROMPT` template
- Validates: score 0-100, tier must be one of [STAT, Urgent, Routine]

**Agent 4 (PatientSummary):**
- Input: `agent2_output: dict, agent3_output: dict`
- Uses `PATIENT_SUMMARY_PROMPT` template
- Validates: all text fields non-empty, questions_to_ask is a list

---

### 8. `app/agents/orchestrator.py` — LangGraph Orchestrator

Implement using **LangGraph** (state-machine-based agent orchestration):

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

class PipelineState(TypedDict):
    report_id: str
    report_text: str
    patient_age: int | None
    modality: str | None
    body_region: str | None
    status: str
    agent1_result: dict | None
    agent2_result: dict | None
    agent3_result: dict | None
    agent4_result: dict | None
    error: str | None

class AgentOrchestrator:
    def __init__(self, medgemma: MedGemmaService, db_session, ws_manager):
        self.agent1 = ReportAnalyzer(medgemma)
        self.agent2 = CriticalExtractor(medgemma)
        self.agent3 = PriorityRanker(medgemma)
        self.agent4 = PatientSummaryGenerator(medgemma)
        self.db = db_session
        self.ws = ws_manager
        self.graph = self._build_graph()

    def _build_graph(self) -> StateGraph:
        graph = StateGraph(PipelineState)

        graph.add_node("analyze", self._run_agent1)
        graph.add_node("extract_critical", self._run_agent2)
        graph.add_node("rank_priority", self._run_agent3)
        graph.add_node("generate_summary", self._run_agent4)
        graph.add_node("save_results", self._save_all_results)

        graph.set_entry_point("analyze")
        graph.add_edge("analyze", "extract_critical")
        graph.add_edge("extract_critical", "rank_priority")
        graph.add_edge("rank_priority", "generate_summary")
        graph.add_edge("generate_summary", "save_results")
        graph.add_edge("save_results", END)

        return graph.compile()

    async def process_report(self, report_id: str, report_text: str, patient_age: int | None = None, modality: str | None = None, body_region: str | None = None) -> PipelineState:
        initial_state: PipelineState = {
            "report_id": report_id,
            "report_text": report_text,
            "patient_age": patient_age,
            "modality": modality,
            "body_region": body_region,
            "status": "received",
            "agent1_result": None,
            "agent2_result": None,
            "agent3_result": None,
            "agent4_result": None,
            "error": None,
        }
        final_state = await self.graph.ainvoke(initial_state)
        return final_state
```

Each `_run_agentN` node:
1. Updates report status in DB
2. Broadcasts WebSocket event: `{"report_id": ..., "agent": "agent1", "status": "started"}`
3. Calls `self.agentN.run(**kwargs)`
4. Broadcasts WebSocket event with result preview
5. Returns updated state

---

### 9. `app/api/reports.py` — Report Endpoints

```
POST   /api/reports                  → Upload a new report, returns report_id
POST   /api/reports/{id}/process     → Trigger agent pipeline (background task)
GET    /api/reports/{id}             → Get report with all results
GET    /api/reports                  → List reports (paginated, filterable by status/modality/tier)
DELETE /api/reports/{id}             → Delete a report
```

**POST /api/reports** implementation:
1. Validate input via `ReportCreate` schema
2. Insert into `reports` table with status="received"
3. Return the created report with ID

**POST /api/reports/{id}/process** implementation:
1. Fetch report from DB
2. Launch `orchestrator.process_report()` as a **background task** (`BackgroundTasks`)
3. Immediately return `{"status": "processing", "report_id": id}`
4. The orchestrator runs through all 4 agents sequentially
5. On completion, final status is set to "complete"
6. On error, status is set to "error" with error details

**GET /api/reports/{id}** implementation:
1. Fetch report with joined agent_results, critical_findings, priority_queue, patient_summaries
2. Return full `ReportOut` schema

**GET /api/reports** implementation:
- Query params: `status`, `tier`, `modality`, `page`, `per_page`, `sort_by` (priority_score, created_at)
- Returns paginated list with priority info

---

### 10. `app/api/queue.py` — Priority Queue Endpoints

```
GET /api/queue                      → Get current priority queue (sorted by priority_score desc)
GET /api/queue/stats                → Get queue statistics
PUT /api/queue/{report_id}/review   → Mark a report as reviewed
```

**GET /api/queue** returns the queue sorted by `priority_score` descending, with STAT items first. Include `time_in_queue` computed as `now() - created_at` in seconds.

---

### 11. `app/api/analytics.py` — Analytics Endpoints

```
GET /api/analytics/dashboard        → Returns AnalyticsDashboard schema
GET /api/analytics/agent-performance → Per-agent timing stats
GET /api/analytics/trends           → Reports over time (hourly/daily)
```

Query the `processing_metrics` table and aggregate. Use SQL `DATE_TRUNC` for time-based grouping.

---

### 12. `app/api/websocket.py` — Real-Time Updates

```python
class ConnectionManager:
    """Manages WebSocket connections for real-time agent updates."""

    def __init__(self):
        self.active_connections: dict[str, list[WebSocket]] = {}  # channel -> connections

    async def connect(self, websocket: WebSocket, channel: str = "default"):
        await websocket.accept()
        self.active_connections.setdefault(channel, []).append(websocket)

    async def broadcast(self, channel: str, message: dict):
        for conn in self.active_connections.get(channel, []):
            await conn.send_json(message)
```

WebSocket endpoint at `/ws/{client_id}`.

Broadcast events:
- `agent_started`: when an agent begins processing
- `agent_completed`: when an agent finishes (with results)
- `report_complete`: when full pipeline finishes
- `queue_updated`: when priority queue changes
- `critical_alert`: when a RED finding is detected (special notification)

---

### 13. `app/api/auth.py` — Authentication

Implement JWT-based auth:

```
POST /api/auth/register    → Create user account
POST /api/auth/login       → Return JWT access token
GET  /api/auth/me          → Get current user
```

Use `python-jose` for JWT. Users have roles: `doctor`, `radiologist`, `admin`. Protect endpoints with role-based middleware. For the demo, include a `/api/auth/demo-login` that returns a token without credentials.

---

### 14. `app/main.py` — App Entry Point

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Radiology Pre-Screening API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "*"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(reports_router, prefix="/api/reports", tags=["reports"])
app.include_router(queue_router, prefix="/api/queue", tags=["queue"])
app.include_router(analytics_router, prefix="/api/analytics", tags=["analytics"])

# WebSocket
app.add_api_websocket_route("/ws/{client_id}", websocket_endpoint)

# Startup/shutdown events for DB pool, Redis, model warmup
@app.on_event("startup")
async def startup(): ...

@app.on_event("shutdown")
async def shutdown(): ...

# Health check
@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}
```

---

### 15. `data/sample_reports.json` — Demo Data

Create 20-30 sample radiology reports covering all severity levels. Include a realistic mix:

- **5 RED (critical)**: PE findings, stroke, aortic dissection, pneumothorax, hemorrhage
- **5 ORANGE (urgent)**: Pneumonia, bowel obstruction, appendicitis, DVT
- **5 YELLOW (semi-urgent)**: Suspicious nodules, fractures, lymphadenopathy
- **10-15 GREEN (routine)**: Normal findings, degenerative changes, stable chronic findings

Each report should have:
```json
{
  "patient_id": "PAT-001",
  "patient_name": "John Smith",
  "patient_age": 67,
  "modality": "CT",
  "body_region": "chest",
  "raw_text": "CLINICAL INDICATION: Shortness of breath.\n\nFINDINGS:\nThere is a filling defect in the right main pulmonary artery consistent with pulmonary embolism. The right ventricle is dilated suggesting right heart strain...\n\nIMPRESSION:\n1. Acute pulmonary embolism involving the right main pulmonary artery.\n2. Right ventricular strain."
}
```

Make the reports medically realistic with proper radiology report structure: Clinical Indication → Technique → Comparison → Findings → Impression.

---

### 16. `docker-compose.yml`

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    env_file: .env
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app/app  # hot reload in dev

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: radiology
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  pgdata:
```

---

### 17. `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

---

### 18. Seed Script — `app/db/seed.py`

A CLI script that:
1. Reads `data/sample_reports.json`
2. Creates a demo user (email: `demo@hospital.org`, password: `demo123`, role: `admin`)
3. Inserts all sample reports into the DB
4. Optionally processes them through the agent pipeline

Run via: `python -m app.db.seed`

---

## KEY IMPLEMENTATION RULES

1. **All DB operations must be async** — Use `AsyncSession` from SQLAlchemy with `asyncpg`
2. **All agent calls must be async** — Use `httpx.AsyncClient` for HF API
3. **Error handling at every stage** — Each agent has retry logic (tenacity), orchestrator catches and logs failures, sets status to "error"
4. **WebSocket updates at every agent transition** — Frontend must see real-time progress  
5. **JSON parsing must be bulletproof** — LLMs return messy output; `_parse_json_response` must handle all edge cases
6. **Type safety** — Use Pydantic schemas for all API boundaries
7. **Structured logging** — Use `structlog` with JSON output, include report_id in all log entries
8. **Idempotency** — Processing the same report twice should overwrite previous results, not duplicate
9. **Demo-friendly** — The `/api/auth/demo-login` should work without registration, seed script should populate realistic data
10. **CORS must be enabled** — Frontend runs on port 3000

---

## API RESPONSE FORMAT

All API responses follow this envelope:

```json
{
  "success": true,
  "data": { ... },
  "message": "optional message",
  "errors": null
}
```

Error responses:
```json
{
  "success": false,
  "data": null,
  "message": "Report not found",
  "errors": [{"field": "report_id", "message": "No report with this ID"}]
}
```

---

## TESTING

Write tests for:
1. **Agent unit tests**: Mock MedGemma responses, verify prompt construction and output validation
2. **API integration tests**: Use `httpx.AsyncClient` with `TestClient`, test all endpoints
3. **Orchestrator tests**: Mock all agents, verify state transitions and error handling
4. **WebSocket tests**: Verify broadcast events during pipeline execution

Use `pytest-asyncio` for async tests. Use `conftest.py` for shared fixtures (test DB, mock MedGemma service).
