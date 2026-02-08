# FRONTEND IMPLEMENTATION PROMPT

## System: Multi-Agent Radiology Pre-Screening System — Frontend

You are building the complete **Next.js 14** frontend for a Multi-Agent Radiology Pre-Screening System. This is a real-time medical dashboard that shows radiology reports being triaged by 4 AI agents (MedGemma), with a priority queue, live agent progress visualization, analytics, and patient summaries. The frontend connects to a FastAPI backend at `http://localhost:8000`.

---

## PROJECT STRUCTURE

Create a Next.js 14 App Router project with this structure:

```
frontend/
├── public/
│   ├── logo.svg                       # App logo
│  
│
├── src/
│   ├── app/
│   │   ├── layout.tsx                 # Root layout (sidebar nav, dark theme)
│   │   ├── page.tsx                   # Dashboard home (redirect or overview)
│   │   ├── globals.css                # Global styles + Tailwind + custom CSS variables
│   │   │
│   │   ├── dashboard/
│   │   │   └── page.tsx               # Doctor Dashboard — main overview
│   │   │
│   │   ├── queue/
│   │   │   └── page.tsx               # Priority Queue — radiologist work queue
│   │   │
│   │   ├── reports/
│   │   │   ├── page.tsx               # Reports list — all reports with filters
│   │   │   ├── new/
│   │   │   │   └── page.tsx           # Upload/submit new report
│   │   │   └── [id]/
│   │   │       └── page.tsx           # Single report detail with agent results
│   │   │
│   │   ├── analytics/
│   │   │   └── page.tsx               # Analytics dashboard with charts
│   │   │
│   │   └── login/
│   │       └── page.tsx               # Login page (with demo login button)
│   │
│   ├── components/
│   │   ├── ui/                        # shadcn/ui components (auto-generated)
│   │   │   ├── button.tsx
│   │   │   ├── card.tsx
│   │   │   ├── badge.tsx
│   │   │   ├── table.tsx
│   │   │   ├── dialog.tsx
│   │   │   ├── input.tsx
│   │   │   ├── textarea.tsx
│   │   │   ├── select.tsx
│   │   │   ├── tabs.tsx
│   │   │   ├── progress.tsx
│   │   │   ├── skeleton.tsx
│   │   │   ├── toast.tsx
│   │   │   ├── dropdown-menu.tsx
│   │   │   ├── avatar.tsx
│   │   │   ├── separator.tsx
│   │   │   └── sheet.tsx
│   │   │
│   │   ├── layout/
│   │   │   ├── sidebar.tsx            # Sidebar navigation
│   │   │   ├── header.tsx             # Top header bar
│   │   │   └── mobile-nav.tsx         # Mobile navigation sheet
│   │   │
│   │   ├── dashboard/
│   │   │   ├── stats-cards.tsx        # KPI stat cards (reports today, critical, avg time)
│   │   │   ├── recent-reports.tsx     # Recent reports table
│   │   │   ├── severity-chart.tsx     # Pie/donut chart of severity distribution
│   │   │   └── live-feed.tsx          # Real-time feed of agent activity
│   │   │
│   │   ├── queue/
│   │   │   ├── queue-table.tsx        # Priority queue table (sortable)
│   │   │   ├── queue-filters.tsx      # Filter bar (tier, modality)
│   │   │   └── queue-item-row.tsx     # Single queue row with severity badge
│   │   │
│   │   ├── reports/
│   │   │   ├── report-form.tsx        # New report submission form
│   │   │   ├── report-list.tsx        # Paginated report list
│   │   │   ├── report-detail.tsx      # Full report detail view
│   │   │   ├── agent-pipeline.tsx     # Visual agent pipeline (the star component)
│   │   │   ├── critical-findings.tsx  # Critical findings display with color coding
│   │   │   ├── priority-badge.tsx     # Priority score badge (STAT/Urgent/Routine)
│   │   │   └── patient-summary.tsx    # Patient-friendly summary card
│   │   │
│   │   └── analytics/
│   │       ├── overview-charts.tsx    # Reports by hour, by modality charts
│   │       ├── agent-perf-chart.tsx   # Agent processing time comparison chart
│   │       └── findings-heatmap.tsx   # Critical findings frequency heatmap
│   │
│   ├── lib/
│   │   ├── api.ts                     # API client (fetch wrapper with auth)
│   │   ├── websocket.ts              # WebSocket connection manager
│   │   ├── utils.ts                   # Utility functions (cn, formatTime, etc.)
│   │   └── constants.ts              # Color maps, tier configs, etc.
│   │
│   ├── hooks/
│   │   ├── use-auth.ts               # Auth context/hook
│   │   ├── use-websocket.ts          # WebSocket hook for real-time updates
│   │   ├── use-reports.ts            # Reports data fetching hook
│   │   ├── use-queue.ts              # Queue data fetching hook
│   │   └── use-analytics.ts          # Analytics data fetching hook
│   │
│   ├── stores/
│   │   ├── auth-store.ts             # Zustand auth store (token, user)
│   │   └── realtime-store.ts         # Zustand store for WebSocket events
│   │
│   └── types/
│       └── index.ts                   # All TypeScript type definitions
│
├── components.json                    # shadcn/ui config
├── tailwind.config.ts
├── next.config.js
├── tsconfig.json
├── package.json
└── .env.local
```

---

## DEPENDENCIES (package.json)

```json
{
  "dependencies": {
    "next": "14.2.x",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "@radix-ui/react-*": "latest",
    "tailwindcss": "^3.4.0",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.5.0",
    "lucide-react": "^0.441.0",
    "recharts": "^2.12.0",
    "zustand": "^4.5.0",
    "date-fns": "^3.6.0",
    "sonner": "^1.5.0",
    "framer-motion": "^11.5.0"
  }
}
```

---

## DESIGN SYSTEM & VISUAL IDENTITY

### Theme: Medical Dark
A professional, high-contrast dark theme inspired by clinical monitoring systems.

```css
:root {
  /* Background layers */
  --bg-primary: #0a0a0f;        /* Near-black base */
  --bg-secondary: #12121a;       /* Card backgrounds */
  --bg-tertiary: #1a1a2e;        /* Hover states, active items */

  /* Text */
  --text-primary: #e4e4ef;
  --text-secondary: #8888a0;
  --text-muted: #555570;

  /* Accent — Medical Blue */
  --accent: #4f8ff7;
  --accent-hover: #3a7ae6;

  /* Severity Colors (CRITICAL — used everywhere) */
  --severity-red: #ef4444;       /* Life-threatening */
  --severity-orange: #f97316;    /* Urgent */
  --severity-yellow: #eab308;    /* Semi-urgent */
  --severity-green: #22c55e;     /* Routine */

  /* Status colors */
  --status-processing: #8b5cf6;  /* Purple — actively processing */
  --status-complete: #22c55e;
  --status-error: #ef4444;

  /* Border */
  --border: #1e1e30;
  --border-highlight: #2a2a45;
}
```

### Typography
- Headings: `Inter` or system font, semibold
- Body: `Inter`, regular, 14px base
- Monospace (data): `JetBrains Mono` or `SF Mono`

### Component Styling Conventions
- Cards: `bg-secondary` with `border` and subtle `shadow-lg`
- All interactive elements have smooth transitions (150ms)
- Use `framer-motion` for page transitions and agent pipeline animations
- Severity badges are pill-shaped with the severity color as background with 20% opacity, text in full color

---

## PAGE-BY-PAGE IMPLEMENTATION

### Page 1: Login (`/login`)

A clean, centered login form with:
- Email + password inputs
- "Sign In" button
- **"Demo Login" button** (prominent, calls `POST /api/auth/demo-login` and auto-logs in)
- App logo and tagline: "Multi-Agent Radiology Pre-Screening"
- Subtle animated background (CSS gradient animation or floating medical icons)

On login success → store JWT in Zustand + localStorage → redirect to `/dashboard`.

---

### Page 2: Dashboard (`/dashboard`) — THE HERO PAGE

This is the first thing judges see. It must be **visually stunning**.

**Layout**: 4-column grid on desktop, stacks on mobile.

#### Row 1: KPI Stat Cards (4 cards)
```
┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌────────────────┐
│ 📋 Reports     │ │ 🔴 Critical    │ │ ⚡ Avg Process  │ │ ✅ Reviewed    │
│    Today       │ │   Findings     │ │    Time         │ │    Today       │
│    47          │ │    8           │ │    23s          │ │    39          │
│   ↑ 12%       │ │   ↑ 3          │ │   ↓ 15%        │ │   ↑ 8%        │
└────────────────┘ └────────────────┘ └────────────────┘ └────────────────┘
```

Each card:
- Large number, small label, trend arrow with percentage
- The "Critical Findings" card pulses with a subtle red glow if count > 0
- Animate numbers counting up on page load (use `framer-motion`)

#### Row 2: Two-column layout

**Left (60%): Recent Reports Table**
- Last 10 reports processed
- Columns: Patient ID, Modality, Findings Preview, Priority (badge), Status, Time
- Priority badge colors: STAT=red, Urgent=orange, Routine=green
- Click row → navigate to `/reports/[id]`
- Status shows animated spinner for in-progress reports

**Right (40%): Live Agent Feed**
- Real-time scrolling feed from WebSocket
- Each entry shows:
  ```
  🔵 Agent 1 (Report Analyzer) completed — PAT-042 — 4.2s
  🟡 Agent 2 (Critical Extractor) started — PAT-043
  🔴 CRITICAL ALERT: PE detected — PAT-042 — STAT priority
  ```
- Color-coded by event type
- Auto-scrolls, max 50 entries
- Animate new entries sliding in from top

#### Row 3: Charts (two-column)

**Left: Severity Distribution** — Donut chart (Recharts)
- Segments: Red, Orange, Yellow, Green with exact severity colors
- Center shows total count
- Animated on load

**Right: Reports by Hour** — Area chart (Recharts)
- X-axis: hours (0-23), Y-axis: report count
- Filled area with gradient
- Current hour highlighted

---

### Page 3: Priority Queue (`/queue`) — RADIOLOGIST VIEW

The main working view for radiologists. Auto-refreshes via WebSocket.

**Layout:**

#### Top: Filter Bar
- Tier filter: All | STAT | Urgent | Routine (toggle buttons, colored)
- Modality filter: All | CT | MRI | XR | US (select dropdown)
- Search: Patient ID search input
- "Refresh" button (though it auto-refreshes)

#### Main: Queue Table
```
┌────┬──────────┬─────────┬────────┬──────────┬──────────────────┬──────────┬──────────┐
│ #  │ Patient  │ Score   │ Tier   │ Modality │ Critical Finding │ In Queue │ Actions  │
├────┼──────────┼─────────┼────────┼──────────┼──────────────────┼──────────┼──────────┤
│ 1  │ PAT-042  │ 92      │ 🔴STAT │ CT       │ Pulmonary Emboli │ 2m 34s   │ [Review] │
│ 2  │ PAT-018  │ 85      │ 🔴STAT │ MRI      │ Acute Stroke     │ 5m 12s   │ [Review] │
│ 3  │ PAT-073  │ 61      │ 🟠Urg  │ CT       │ Bowel Obstruct.  │ 12m 45s  │ [Review] │
│ 4  │ PAT-129  │ 35      │ 🟢Rtn  │ XR       │ Mild degenerat.  │ 45m 22s  │ [Review] │
└────┴──────────┴─────────┴────────┴──────────┴──────────────────┴──────────┴──────────┘
```

- Sorted by priority_score descending (STAT items at top)
- `In Queue` column is a **live timer** that ticks every second (use `useEffect` interval)
- STAT rows have a subtle red left border and very faint red background
- Urgent rows have orange left border
- "Review" button opens the report detail or marks as reviewed
- **Row animation**: New items slide in with `framer-motion`, re-sorting animates rows moving
- Empty state: "No reports in queue — all caught up! ✓"

---

### Page 4: Submit Report (`/reports/new`)

A form for uploading/pasting a new radiology report.

**Form Fields:**
- Patient ID (text input, required)
- Patient Name (text input, optional)
- Patient Age (number input, optional)
- Modality (select: CT, MRI, XR, US)
- Body Region (select: Chest, Abdomen, Head, Spine, Pelvis, Extremity, Other)
- Report Text (large textarea, min 10 rows, required — this is the radiology report)

**Actions:**
- "Submit & Process" button → `POST /api/reports` then `POST /api/reports/{id}/process`
- After submission → redirect to `/reports/{id}` to watch agents process in real-time

**Extra: Demo Quick-Fill**
- 3-4 buttons at the top: "Load Sample: Critical PE" / "Load Sample: Routine Chest" / "Load Sample: Urgent Appendicitis"
- Clicking fills the form with a sample report for quick demo

---

### Page 5: Report Detail (`/reports/[id]`) — THE SHOWCASE PAGE

This is the most important page for demonstrating the agentic workflow. It must clearly show the 4-agent pipeline and their outputs.

**Layout: Two-column on desktop**

#### Left Column (55%): Report & Agent Pipeline

**Section 1: Report Header**
```
┌──────────────────────────────────────────────────────────┐
│ Patient: PAT-042 (John Smith, 67yo)                      │
│ Modality: CT  |  Region: Chest  |  Submitted: 2 min ago │
│ Status: ████████████████████░░░░░ Processing (Agent 3)   │
└──────────────────────────────────────────────────────────┘
```
- Overall progress bar showing which agent is active
- Status text updates in real-time via WebSocket

**Section 2: Original Report Text**
- Collapsible card showing the raw radiology report
- Monospace font, syntax-highlighted medical terms (optional)

**Section 3: Agent Pipeline Visualization** ⭐ THE STAR COMPONENT ⭐

This is the **centerpiece** of the demo. A visual pipeline showing 4 agents in sequence:

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  🔍 Report   │───▶│  🚨 Critical │───▶│  📊 Priority │───▶│  📝 Patient  │
│   Analyzer   │    │  Extractor   │    │    Ranker    │    │   Summary    │
│              │    │              │    │              │    │              │
│  ✅ 4.2s     │    │  ⏳ Running  │    │  ⬜ Pending  │    │  ⬜ Pending  │
└──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
```

**States for each agent card:**
1. **Pending** (gray): Not started yet. Gray border, dimmed text.
2. **Running** (purple pulse): Currently processing. Purple border with glow animation, spinning loader icon, elapsed time counter ticking.
3. **Completed** (green): Done. Green border, checkmark icon, processing time shown.
4. **Error** (red): Failed. Red border, X icon, error message.

**Connecting arrows** between agents animate sequentially (left-to-right fill with accent color as each agent completes).

**When an agent completes**, its card expands downward (animated) to show a **preview of its output**:

- Agent 1 card expands to show: Modality detected, Body Region, # of findings extracted
- Agent 2 card expands to show: List of critical findings with colored severity badges
- Agent 3 card expands to show: Large priority score number with tier badge
- Agent 4 card expands to show: First line of patient summary

**All transitions use `framer-motion`** — `AnimatePresence`, `layout` animations.

#### Right Column (45%): Results

**Section 1: Priority Score** (shown after Agent 3 completes)
```
┌──────────────────────────────────┐
│        Priority Score            │
│                                  │
│           🔴 92                  │
│          STAT                    │
│                                  │
│  "Immediate radiologist review   │
│   required. Notify attending."   │
│                                  │
│  Reasoning: Large PE with right  │
│  heart strain in 67yo patient... │
└──────────────────────────────────┘
```
- Score number is LARGE (48px+), colored by tier
- Circular progress ring around the score
- Fade-in animation on appear

**Section 2: Critical Findings** (shown after Agent 2 completes)
```
┌──────────────────────────────────┐
│ ⚠️ Critical Findings             │
│                                  │
│ 🔴 Pulmonary Embolism    94%    │
│    "filling defect in right      │
│     main pulmonary artery"       │
│    ICD: I26.99                   │
│                                  │
│ 🔴 RV Strain             88%    │
│    "right ventricle is dilated"  │
│    ICD: I26.09                   │
│                                  │
│ 🟢 Atherosclerosis       72%    │
│    "calcified plaques in aorta"  │
│    ICD: I70.0                    │
└──────────────────────────────────┘
```
- Each finding is a card with colored left border (severity color)
- Confidence shown as a progress bar
- Evidence is a blockquote from the report
- Stagger-animate findings appearing one by one

**Section 3: Patient Summary** (shown after Agent 4 completes)
```
┌──────────────────────────────────┐
│ 📋 Patient Summary               │
│ Reading Level: Grade 6           │
│                                  │
│ What was found:                  │
│ Your CT scan showed a blood clot │
│ in the main blood vessel of your │
│ right lung...                    │
│                                  │
│ What it means:                   │
│ This is a serious condition that │
│ needs treatment right away...    │
│                                  │
│ Next steps:                      │
│ • Your doctor will start blood   │
│   thinning medication...         │
│                                  │
│ Questions to ask your doctor:    │
│ • How long will I need to take   │
│   blood thinners?                │
│ • What signs should I watch for? │
└──────────────────────────────────┘
```
- Clean, easy-to-read typography
- Each section separated by a subtle divider
- "Copy Summary" button to copy as text
- "Print" button for patient handout

---

### Page 6: Reports List (`/reports`)

A paginated, filterable table of all reports.

**Filters:**
- Status: All | Processing | Complete | Error (toggle buttons)
- Tier: All | STAT | Urgent | Routine
- Modality: All | CT | MRI | XR | US
- Date range picker
- Search by patient ID

**Table Columns:**
| Patient ID | Name | Age | Modality | Region | Status | Priority | Findings | Submitted | Actions |

- Pagination: 20 items per page, Previous/Next buttons
- Click row → open report detail

---

### Page 7: Analytics (`/analytics`)

4-chart dashboard with aggregate statistics.

**Chart 1: Reports Over Time** (Area chart)
- Hourly report volume for last 24 hours
- Stacked by severity tier

**Chart 2: Severity Distribution** (Donut chart)
- Red/Orange/Yellow/Green proportions
- Interactive — click segment to filter

**Chart 3: Agent Performance** (Bar chart)
- Average processing time per agent
- Bars colored by agent
- Shows Agent 1: 4.2s, Agent 2: 7.8s, Agent 3: 2.9s, Agent 4: 6.1s

**Chart 4: Modality Distribution** (Horizontal bar chart)
- CT, MRI, XR, US with counts

**Stats Row at Top:**
- Total reports processed (all time)
- Average processing time
- Critical detection rate
- Reports reviewed today

---

## CRITICAL COMPONENTS — DETAILED SPECS

### A. `lib/api.ts` — API Client

```typescript
const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

class ApiClient {
  private token: string | null = null;

  setToken(token: string) { this.token = token; }
  clearToken() { this.token = null; }

  private async request<T>(path: string, options?: RequestInit): Promise<T> {
    const headers: HeadersInit = {
      "Content-Type": "application/json",
      ...(this.token ? { Authorization: `Bearer ${this.token}` } : {}),
    };
    const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new ApiError(res.status, err.message || "Request failed");
    }
    const json = await res.json();
    return json.data ?? json;
  }

  // Auth
  login(email: string, password: string) { return this.request<{token: string}>("/api/auth/login", { method: "POST", body: JSON.stringify({email, password}) }); }
  demoLogin() { return this.request<{token: string}>("/api/auth/demo-login", { method: "POST" }); }

  // Reports
  getReports(params?: URLSearchParams) { return this.request<PaginatedResponse<Report>>(`/api/reports?${params || ""}`); }
  getReport(id: string) { return this.request<Report>(`/api/reports/${id}`); }
  createReport(data: CreateReportInput) { return this.request<Report>("/api/reports", { method: "POST", body: JSON.stringify(data) }); }
  processReport(id: string) { return this.request<{status: string}>(`/api/reports/${id}/process`, { method: "POST" }); }

  // Queue
  getQueue(params?: URLSearchParams) { return this.request<QueueItem[]>(`/api/queue?${params || ""}`); }
  markReviewed(reportId: string) { return this.request<void>(`/api/queue/${reportId}/review`, { method: "PUT" }); }

  // Analytics
  getDashboard() { return this.request<AnalyticsDashboard>("/api/analytics/dashboard"); }
}

export const api = new ApiClient();
```

---

### B. `lib/websocket.ts` — WebSocket Manager

```typescript
class WebSocketManager {
  private ws: WebSocket | null = null;
  private listeners: Map<string, Set<(data: any) => void>> = new Map();
  private reconnectTimer: NodeJS.Timeout | null = null;

  connect(clientId: string) {
    const WS_URL = process.env.NEXT_PUBLIC_WS_URL || "ws://localhost:8000";
    this.ws = new WebSocket(`${WS_URL}/ws/${clientId}`);

    this.ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      const eventType = data.event; // "agent_started", "agent_completed", "report_complete", "critical_alert", "queue_updated"
      this.listeners.get(eventType)?.forEach(cb => cb(data));
      this.listeners.get("*")?.forEach(cb => cb(data)); // wildcard listeners
    };

    this.ws.onclose = () => {
      // Auto-reconnect after 3 seconds
      this.reconnectTimer = setTimeout(() => this.connect(clientId), 3000);
    };
  }

  on(event: string, callback: (data: any) => void) { ... }
  off(event: string, callback: (data: any) => void) { ... }
  disconnect() { ... }
}

export const wsManager = new WebSocketManager();
```

---

### C. `hooks/use-websocket.ts` — React Hook

```typescript
export function useWebSocket() {
  const addEvent = useRealtimeStore(s => s.addEvent);
  const updateReportStatus = useRealtimeStore(s => s.updateReportStatus);

  useEffect(() => {
    const clientId = crypto.randomUUID();
    wsManager.connect(clientId);

    wsManager.on("agent_started", (data) => {
      addEvent({ type: "agent_started", ...data, timestamp: Date.now() });
      updateReportStatus(data.report_id, `running_${data.agent_name}`);
    });

    wsManager.on("agent_completed", (data) => {
      addEvent({ type: "agent_completed", ...data, timestamp: Date.now() });
    });

    wsManager.on("critical_alert", (data) => {
      // Show toast notification for critical findings
      toast.error(`🚨 Critical Finding: ${data.finding}`, { duration: 10000 });
    });

    wsManager.on("report_complete", (data) => {
      updateReportStatus(data.report_id, "complete");
      // Trigger queue refetch
    });

    return () => wsManager.disconnect();
  }, []);
}
```

---

### D. `stores/realtime-store.ts` — Zustand Store

```typescript
interface RealtimeState {
  events: AgentEvent[];             // rolling buffer of last 100 events
  reportStatuses: Map<string, string>; // report_id → current status
  addEvent: (event: AgentEvent) => void;
  updateReportStatus: (id: string, status: string) => void;
}

export const useRealtimeStore = create<RealtimeState>((set) => ({
  events: [],
  reportStatuses: new Map(),
  addEvent: (event) => set((s) => ({
    events: [event, ...s.events].slice(0, 100) // keep last 100
  })),
  updateReportStatus: (id, status) => set((s) => {
    const map = new Map(s.reportStatuses);
    map.set(id, status);
    return { reportStatuses: map };
  }),
}));
```

---

### E. `types/index.ts` — Type Definitions

```typescript
export interface Report {
  id: string;
  patient_id: string;
  patient_name: string | null;
  patient_age: number | null;
  modality: "CT" | "MRI" | "XR" | "US" | null;
  body_region: string | null;
  raw_text: string;
  status: ReportStatus;
  created_at: string;
  critical_findings: CriticalFinding[] | null;
  priority: PriorityInfo | null;
  patient_summary: PatientSummary | null;
  agent_results: AgentResult[] | null;
}

export type ReportStatus = "received" | "analyzing" | "extracting" | "prioritizing" | "summarizing" | "complete" | "error";

export interface CriticalFinding {
  finding: string;
  category: "red" | "orange" | "yellow" | "green";
  confidence: number;
  evidence: string | null;
  icd_code: string | null;
}

export interface PriorityInfo {
  priority_score: number;
  tier: "STAT" | "Urgent" | "Routine";
  recommended_action: string;
  reasoning: string;
}

export interface PatientSummary {
  what_was_found: string;
  what_it_means: string;
  next_steps: string;
  questions_to_ask: string[];
  doctor_talking_points: string[];
  readability_score: number | null;
}

export interface AgentResult {
  agent_name: string;
  output: Record<string, any>;
  processing_time_ms: number;
  created_at: string;
}

export interface QueueItem {
  report_id: string;
  patient_id: string;
  patient_name: string | null;
  priority_score: number;
  tier: "STAT" | "Urgent" | "Routine";
  category: string;
  modality: string | null;
  time_in_queue: number;
  status: string;
}

export interface AgentEvent {
  type: "agent_started" | "agent_completed" | "report_complete" | "critical_alert" | "queue_updated";
  report_id: string;
  agent_name?: string;
  processing_time_ms?: number;
  timestamp: number;
  result_preview?: Record<string, any>;
  finding?: string;
}

export interface AnalyticsDashboard {
  total_reports_today: number;
  reports_by_tier: Record<string, number>;
  avg_processing_time_ms: number;
  critical_findings_count: number;
  reports_by_modality: Record<string, number>;
  reports_by_hour: { hour: number; count: number }[];
  agent_performance: Record<string, number>;
}
```

---

### F. `lib/constants.ts` — Color Maps & Config

```typescript
export const SEVERITY_COLORS = {
  red: { bg: "bg-red-500/15", text: "text-red-400", border: "border-red-500", dot: "bg-red-500", label: "Critical" },
  orange: { bg: "bg-orange-500/15", text: "text-orange-400", border: "border-orange-500", dot: "bg-orange-500", label: "Urgent" },
  yellow: { bg: "bg-yellow-500/15", text: "text-yellow-400", border: "border-yellow-500", dot: "bg-yellow-500", label: "Semi-Urgent" },
  green: { bg: "bg-green-500/15", text: "text-green-400", border: "border-green-500", dot: "bg-green-500", label: "Routine" },
} as const;

export const TIER_COLORS = {
  STAT: { bg: "bg-red-500/15", text: "text-red-400", border: "border-red-500" },
  Urgent: { bg: "bg-orange-500/15", text: "text-orange-400", border: "border-orange-500" },
  Routine: { bg: "bg-green-500/15", text: "text-green-400", border: "border-green-500" },
} as const;

export const AGENT_INFO = {
  report_analyzer: { name: "Report Analyzer", icon: "Search", description: "Extracts structured data from report" },
  critical_extractor: { name: "Critical Extractor", icon: "AlertTriangle", description: "Identifies life-threatening findings" },
  priority_ranker: { name: "Priority Ranker", icon: "BarChart3", description: "Calculates urgency score" },
  patient_summary: { name: "Patient Summary", icon: "FileText", description: "Generates patient-friendly summary" },
} as const;

export const AGENT_ORDER = ["report_analyzer", "critical_extractor", "priority_ranker", "patient_summary"] as const;
```

---

## LAYOUT & NAVIGATION

### Root Layout (`app/layout.tsx`)

```
┌──────┬──────────────────────────────────────────────┐
│      │  Header: App Title | User Menu | Notifications│
│  S   ├──────────────────────────────────────────────│
│  I   │                                              │
│  D   │           Page Content                       │
│  E   │                                              │
│  B   │                                              │
│  A   │                                              │
│  R   │                                              │
│      │                                              │
└──────┴──────────────────────────────────────────────┘
```

**Sidebar Navigation Items:**
1. 🏠 Dashboard (`/dashboard`)
2. 📋 Queue (`/queue`) — shows badge with STAT count
3. 📄 Reports (`/reports`)
4. ➕ New Report (`/reports/new`)
5. 📊 Analytics (`/analytics`)
6. ── separator ──
7. ⚙️ Settings (placeholder)

- Sidebar is collapsible (icon-only mode)
- Active route highlighted with accent color
- On mobile: sidebar becomes a sheet/drawer

---

## ANIMATION SPECIFICATIONS

### Agent Pipeline Animations (most important)

Use `framer-motion` throughout:

1. **Agent card state change** → `animate={{ borderColor, backgroundColor }}` with 300ms transition
2. **Running state** → Apply CSS `@keyframes pulse` on border with purple glow: `box-shadow: 0 0 15px rgba(139, 92, 246, 0.3)`
3. **Completion** → Brief green flash, then settle to green border
4. **Output expand** → `AnimatePresence` with `initial={{ height: 0, opacity: 0 }}` `animate={{ height: "auto", opacity: 1 }}`
5. **Connecting arrows** → SVG path with `stroke-dasharray` animation, filling left-to-right as agents complete
6. **Score reveal** → Counter animation from 0 to final score (use counting animation over 1 second)
7. **Critical finding appear** → Stagger children with 150ms delay between each

### Page Transitions
- Wrap page content in `motion.div` with fade + slight slide-up
- `initial={{ opacity: 0, y: 10 }}` → `animate={{ opacity: 1, y: 0 }}`

### Queue Updates
- New items: `layoutId` on rows, `AnimatePresence` for enter/exit
- Re-sorting: rows smoothly slide to new positions using `layout` prop

---

## RESPONSIVE DESIGN

- **Desktop (1280px+)**: Full sidebar, multi-column layouts
- **Tablet (768-1279px)**: Collapsed sidebar (icons only), 2-column layouts
- **Mobile (<768px)**: No sidebar (hamburger → sheet), single column, stacked cards

All charts resize. Queue table becomes card-based on mobile. Agent pipeline stacks vertically on mobile.

---

## ENV VARIABLES

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

---

## KEY IMPLEMENTATION RULES

1. **Use App Router** — All pages are Server Components by default; add `"use client"` only where needed (interactive components, hooks)
2. **shadcn/ui for all base components** — Install via CLI: `npx shadcn-ui@latest add button card badge table dialog input textarea select tabs progress skeleton toast dropdown-menu avatar separator sheet`
3. **TanStack Query (React Query) or SWR for data fetching** — Cache, refetch intervals (5s for queue, 30s for analytics), invalidation on WebSocket events
4. **Zustand for global state** — Auth token, WebSocket events, UI state
5. **Recharts for all charts** — Consistent styling, dark theme, responsive
6. **framer-motion for all animations** — Pipeline visualization, page transitions, number counting
7. **Toast notifications via Sonner** — Critical alerts, processing complete, errors
8. **Auto-refetch**: Queue page refetches every 5 seconds + on WebSocket "queue_updated" event. Dashboard refetches every 15 seconds.
9. **Loading states**: Show `Skeleton` components while data loads. Never show blank pages.
10. **Error states**: Show clear error messages with retry buttons. Never show raw error objects.
11. **Empty states**: Each page/table has a designed empty state with icon + message + action button.
12. **Dark theme only** — No light mode toggle needed. Everything is dark.
13. **Accessibility**: All interactive elements keyboard navigable, proper ARIA labels, color alone never conveys meaning (always pair with text/icon).
