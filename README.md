# AI Software House Agent

A multi-agent AI system that transforms a plain-English software idea into a full project package — business analysis, system architecture, project plan, cost estimation, and generated code scaffold — in a single pipeline run.

---

## What This Is

You type an idea like *"Build a ride-hailing app like Uber"* and the system runs it through five sequential AI agents, each building on the last, and returns a structured output covering every phase of a real software project. The frontend renders each output in a dedicated tab with proper formatting rather than raw JSON dumps.

This is not a chatbot. It is a deterministic multi-agent pipeline where each agent has a single, scoped job.

---

## Tech Stack

### Backend
| Layer | Technology |
|---|---|
| API Framework | FastAPI |
| Runtime | Python 3.10+ |
| LLM Provider | Groq SDK (LLaMA 3.3 70B) |
| Agent Architecture | Custom base agent + 5 specialised agents |
| JSON Parsing | Custom `extract_json()` utility (strips markdown fences from LLM output) |
| Server | Uvicorn (ASGI) |
| CORS | FastAPI `CORSMiddleware` |

### Frontend
| Layer | Technology |
|---|---|
| Framework | React 19 (Vite) |
| HTTP Client | Axios |
| Styling | Plain CSS with CSS custom properties (no Tailwind runtime needed) |
| Theme | System-aware dark/light with manual toggle, persisted via `localStorage` |
| Build Tool | Vite 8 |

---

## Project Structure

```
AI-Software-House-Agent/
│
├── app/
│   ├── main.py                        # FastAPI app, CORS middleware, router mount
│   ├── routes/
│   │   └── analysis_route.py          # POST /analyze — orchestrates all 5 agents
│   ├── agents/
│   │   ├── base_agent.py              # Base class: LLM client init, shared generate()
│   │   ├── business_analyst.py        # Agent 1: idea → requirements + features
│   │   ├── software_architect.py      # Agent 2: requirements → tech stack + DB + API design
│   │   ├── project_manager.py         # Agent 3: design → phases + milestones + team roles
│   │   ├── cost_estimator.py          # Agent 4: full context → hours + cost + risk factors
│   │   └── code_generator.py          # Agent 5: architecture → project scaffold (files + folders)
│   ├── models/
│   │   └── project_request.py         # Pydantic request model: { idea, business_analysis }
│   ├── services/
│   │   ├── file_writer.py             # Writes generated files to generated_projects/<name>/
│   │   └── project_exporter.py        # Zips the generated project folder
│   └── utils/
│       ├── json_parser.py             # extract_json(): strips LLM markdown fences before parsing
│       └── validators.py              # validate_generated_project(): checks output structure
│
├── ai-dashboard/                      # React + Vite frontend
│   └── src/
│       ├── api/
│       │   └── client.js              # Axios instance, baseURL: http://localhost:8000
│       ├── pages/
│       │   ├── Dashboard.jsx          # Main page: input → loading → results
│       │   └── Dashboard.css
│       ├── components/
│       │   ├── InputBox.jsx/css       # Textarea + Generate button, Ctrl+Enter support
│       │   ├── Loading.jsx/css        # Spinner + pipeline step badges
│       │   ├── ResultTabs.jsx/css     # Tab switcher: Business / Architecture / Plan / Cost / Code
│       │   ├── CostCard.jsx/css       # Cost breakdown with proportional bar chart
│       │   └── CodeViewer.jsx/css     # File explorer sidebar + code preview panel
│       ├── App.jsx                    # Theme state, dark class on <html>
│       ├── main.jsx
│       └── index.css                  # CSS custom properties, dark theme via .dark class
│
├── generated_projects/                # Output folder — created at runtime by FileWriter
├── .env                               # API keys (not committed)
├── requirements.txt
└── README.md
```

---

## How the Pipeline Works

Every request to `POST /analyze` runs agents sequentially. Each agent receives the output of all previous agents as context.

```
User Idea (string)
        │
        ▼
┌─────────────────────┐
│  BusinessAnalystAgent│  → project_name, summary, features, functional + non-functional requirements
└─────────────────────┘
        │
        ▼
┌──────────────────────────┐
│  SoftwareArchitectAgent  │  → tech stack, database schema, API endpoints, folder structure
└──────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│  ProjectManagerAgent    │  → phases, milestones, timeline, team roles
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│  CostEstimatorAgent     │  → estimated hours, USD cost, per-role breakdown, risk factors
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│  CodeGeneratorAgent     │  → project_structure (folders), files[] (path + type + content)
└─────────────────────────┘
        │
        ▼
  JSON response to frontend
```

Each agent:
1. Builds a prompt using the inputs it receives
2. Calls the LLM via `self.llm.generate(prompt)`
3. Parses the response through `extract_json()` which strips markdown code fences before `json.loads()`
4. Returns a plain Python dict

The route collects all outputs and returns them in a single JSON response.

---

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get a free key at [console.groq.com](https://console.groq.com).

---

## Installation and Running

### Prerequisites
- Python 3.10 or higher
- Node.js 18 or higher
- A Groq API key

---

### Backend Setup

```bash
# From project root: D:\Projects\AI-Software-House-Agent

# Create and activate virtual environment (Windows)
python -m venv .venv
.venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# If requirements.txt doesn't exist yet, install manually:
pip install fastapi uvicorn python-dotenv groq pydantic

# Run the backend
python -m uvicorn app.main:app --reload
```

Backend runs at: `http://localhost:8000`  
Swagger UI (test endpoints): `http://localhost:8000/docs`

---

### Frontend Setup

```bash
# From the ai-dashboard folder
cd ai-dashboard

# Install Node dependencies
npm install

# Run the frontend dev server
npm run dev
```

Frontend runs at: `http://localhost:5173`

---

### Running Both Together

Open two terminals:

**Terminal 1 (backend):**
```bash
.venv\Scripts\activate
python -m uvicorn app.main:app --reload
```

**Terminal 2 (frontend):**
```bash
cd ai-dashboard
npm run dev
```

Then open `http://localhost:5173` in your browser.

---

## API Reference

### `POST /analyze`

**Request body:**
```json
{
  "idea": "Build a ride-hailing app like Uber"
}
```

**Response:**
```json
{
  "business_analysis": { ... },
  "software_architecture": { ... },
  "project_plan": { ... },
  "cost_estimation": { ... },
  "generated_code": {
    "project_structure": { "root": "ProjectName", "folders": [] },
    "files": [
      { "path": "backend/server.js", "type": "express", "content": "..." }
    ]
  }
}
```

The `generated_code` field will be `null` if the code generation agent fails — the other four fields are always returned regardless.

---

## Dependencies

### Python (`requirements.txt`)
```
fastapi
uvicorn[standard]
python-dotenv
groq
pydantic
```

### Node (`ai-dashboard/package.json`)
```
react, react-dom       — UI framework
axios                  — HTTP client for API calls
vite                   — Build tool and dev server
@vitejs/plugin-react   — React JSX transform for Vite
```

---

## Known Limitations

- Code generation is the most failure-prone step. The LLM occasionally returns malformed JSON despite the prompt instructions. The backend catches this and returns `null` for `generated_code` rather than crashing the full response.
- Each request takes 30–90 seconds depending on Groq API response times — five sequential LLM calls with no parallelism.
- No request queuing or timeout handling. Long-running requests will simply keep the loading spinner active until the backend responds or the connection drops.
- No authentication. The API is open on localhost only.

---

## Built By

Shahzad Akbar — AI Engineer / Full-Stack Developer  
[linkedin.com/in/shahzadakbar369](https://linkedin.com/in/shahzadakbar369) · [github.com/shahzadakbar369](https://github.com/shahzadakbar369)