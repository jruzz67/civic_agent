# Civic-Agent-Net  
**Hyperlocal Multi-Agent Orchestrator for Municipal Complaints**

An AI-powered, agentic platform that solves the real-world problem of slow, siloed municipal complaint resolution in Indian cities (especially Tamil Nadu).

## The Problem

In cities like Chennai, public works complaints (potholes, water leaks, flooding, power outages) often involve **multiple departments** (Water, Roads, Electricity, Sanitation). Current systems:
- Route complaints **sequentially** → cause delays (average 22 days in many urban areas)
- Lack real-time tracking → citizens repeatedly call/report
- No automatic cross-department coordination → duplicate work, lost information, frustration

Result: Reduced trust in civic services, safety risks, wasted resources.

## Our Solution – Civic-Agent-Net

We built an **agentic AI coordination platform** that:
- Lets citizens report issues with photo + location pin
- Uses **Gemini 1.5 Flash** to analyze description + image → auto-categorize departments with reasoning
- Creates parallel tasks across departments instantly
- Workers mark tasks "Done" → real-time progress updates visible to citizens
- Shows **progress bar** (e.g. 50% when 2/4 tasks completed)

Goal: Reduce resolution time from ~22 days → under a week with transparency & accountability.

### Key Features (Current Implementation)
- Multimodal complaint submission (text + image upload to Supabase Storage)
- Hyperlocal map pinning (Leaflet + OpenStreetMap) with city auto-centering (Chennai, Madurai, Coimbatore)
- AI-driven department detection & parallel task creation
- Real-time dashboard (citizen sees progress bar + photo + map; worker sees assigned tasks)
- Worker can mark tasks "Completed" → instant update via Supabase Realtime
- First-come-first-serve sorting of complaints (oldest first)
- Clean UI with Tailwind + single-file React (no build step)

### Tech Stack
- **Frontend**: HTML + React (via CDN), Tailwind CSS, Leaflet.js, Axios, Supabase JS
- **Backend**: FastAPI (Python), Google Gemini (gemini-2.5-flash for multimodal analysis)
- **Database & Storage**: Supabase (PostgreSQL + Storage bucket for images)
- **Realtime**: Supabase Realtime subscriptions
- **Deployment-ready**: Local dev setup (can be hosted on Render/Vercel + Supabase)

### Current Status (as of Jan 14, 2026)
- Fully functional end-to-end flow:
  - Citizen reports → image + location + description → AI analyzes → tasks created
  - Worker marks done → citizen sees progress bar update live
  - Images upload to Supabase public bucket and display
  - Location pins show on embedded OSM map
  - Sorting by creation time (oldest first)
- Tested with multiple complaints (flooding, potholes, etc.)
- RLS policy fixed for public uploads
- No authentication yet (demo-friendly anon access)

### Demo Highlights / Results
- Submitted "due to heavy rain, flood came" in Coimbatore → AI correctly assigned tasks to all 4 departments
- Worker marked one task done → progress bar updated to 25% instantly
- Photo upload + display works
- Map centers to selected city + allows precise pinning
- Resolution simulation: from report → all tasks done → 100% progress in seconds

### What's Next (Future Roadmap)
- Integrate **CrewAI** for true multi-agent orchestration (Classifier → Coordinator → Monitor agents)
- Add multilingual support (Tamil + English via Gemini translation)
- Worker task notes + photo updates
- Predictive hotspot analysis (using embeddings + pgvector)
- Integration with Tamil Nadu govt APIs (CM Cell, ward-level routing)
- Deploy to production (Vercel for frontend, Render for FastAPI, Supabase prod)

### How to Run Locally
1. Clone repo
2. Backend: `cd backend`, `python -m venv venv`, `.\venv\Scripts\activate`, `pip install -r requirements.txt`, `python main.py`
3. Frontend: Open `index.html` in browser (no build needed)
4. Supabase: Create `complaints` & `tasks` tables + `complaints-images` public bucket + RLS policy for uploads


Last updated: January 14, 2026