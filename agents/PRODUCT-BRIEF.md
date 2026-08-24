# Forecasting Strategy Agent - Product Brief

**Status:** PM Validation
**Date:** 2026-01-02
**Version:** 1.0

---

## Executive Summary

A dashboard + conversational AI system that transforms time series forecasts into strategic business decisions. Users see visual forecasts and engage in dialogue about scenarios, risks, and action plans.

**Dual Purpose:**
1. **Portfolio demonstration** - End-to-end showcase of strategy, technology, and implementation
2. **Productization path** - Foundation for SaaS offering to SMB managers/owners

---

## 1. Problem Statement

### The Problem

Small-to-medium business managers need to make forward-looking decisions, but:
- Forecasting tools show numbers without strategic context
- "What if" scenario planning requires manual spreadsheet work
- Gap between seeing a forecast and knowing what to DO about it
- Data pipelines are fragile; insights break when data updates

### The Opportunity

LLMs can bridge the gap between **data presentation** and **strategic dialogue**:
- See the forecast (dashboard)
- Ask "what does this mean?" (conversation)
- Explore "what if X happens?" (scenarios)
- Get "here's what I'd recommend" (strategy)

### Why This Matters for Portfolio

Demonstrates the complete value chain:

```
Strategy → Technology → Implementation → Business Value
    ↓           ↓              ↓              ↓
 "What       LangGraph     Working        Measurable
 problem?"   + Dashboard    System         Outcomes
```

Most portfolios show ONE of these. This shows ALL of them working together.

---

## 2. User Definition

### Primary Persona: Business Manager/Owner

**Who:** Operations manager, small business owner, department head

**Characteristics:**
- Comfortable with dashboards (uses Excel, maybe Tableau)
- Not a data scientist (won't write Python)
- Makes resource allocation decisions
- Needs to justify decisions to stakeholders
- Time-constrained (wants answers in minutes)

**Example User:**
> "Mike runs a regional bike distributorship. He needs to decide Q2 inventory levels and marketing spend. He can read a chart but doesn't know how to build forecasting models or run scenario analyses."

### Secondary Persona: Portfolio Reviewer

**Who:** Hiring manager, client evaluating capabilities, investor

**What they're evaluating:**
- Can this person think strategically about business problems?
- Can they architect and implement AI solutions?
- Do they understand the full stack from data to decisions?
- Is this productizable or just a demo?

---

## 3. Product Definition

### Interaction Model: Dashboard + Conversation

**NOT just chat. NOT just dashboard. Both together.**

```
┌─────────────────────────────────────────────────────────────────┐
│                    FORECASTING STRATEGY AGENT                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────┐  ┌──────────────────────┐  │
│  │         DASHBOARD               │  │    CONVERSATION      │  │
│  │                                 │  │                      │  │
│  │  [Revenue Forecast Chart]       │  │ You: What's driving  │  │
│  │  ████████████░░░░               │  │ the Q2 dip?          │  │
│  │                                 │  │                      │  │
│  │  [Category Breakdown]           │  │ Agent: The dip is    │  │
│  │  Mountain: $340K                │  │ driven by Mountain   │  │
│  │  Road: $280K                    │  │ bikes, which show    │  │
│  │  Accessories: $120K             │  │ seasonal decline...  │  │
│  │                                 │  │                      │  │
│  │  [Confidence Intervals]         │  │ You: What if we      │  │
│  │  Base: $740K                    │  │ push accessories?    │  │
│  │  Low: $680K | High: $810K       │  │                      │  │
│  │                                 │  │ Agent: [Updates      │  │
│  │  [Scenario Selector]            │  │ dashboard with new   │  │
│  │  ○ Base  ○ Optimistic  ○ Risk   │  │ scenario]            │  │
│  │                                 │  │                      │  │
│  └─────────────────────────────────┘  └──────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Key Principle:** Conversation can UPDATE the dashboard (scenarios, filters, time ranges)

### What This Product IS

1. **Visual-first** - Dashboard presents forecasts with charts
2. **Conversationally interactive** - Ask questions, explore scenarios
3. **Strategy-oriented** - Goes beyond "here's the number" to "here's what to do"
4. **Pipeline-aware** - Shows how data flows from source to insight
5. **Scenario-capable** - Model different futures, compare outcomes

### What This Product is NOT

1. **Not a BI tool** - Won't connect to arbitrary data sources (v1)
2. **Not real-time** - Uses batch forecasts, not streaming
3. **Not prescriptive AI** - Recommends, doesn't decide
4. **Not multi-tenant** - Single user/dataset for v1

### Data Pipeline Demonstration

Part of the portfolio value is showing the FULL pipeline:

```
Raw Data → Database → Forecast Model → Agent Tools → Dashboard + Chat
    │          │            │              │              │
  Excel     SQLite       ARIMA         LangGraph      Streamlit
  Upload    Storage    (sktime)       Tool Calls      + LLM
```

**Even with static bike data, we demonstrate:**
- How new data would flow through
- Database as source of truth
- Forecast refresh on data change
- Agent using fresh forecasts

---

## 4. Core User Stories

### Story 1: Forecast Overview
> **As a** business manager opening the tool
> **I want to** see my revenue forecast with key metrics at a glance
> **So that** I understand the baseline before diving into details

**Dashboard shows:**
- Revenue forecast chart (historical + projected)
- Confidence intervals
- Key metrics: projected total, YoY change, risk indicators

**Conversation:**
```
Agent: Your Q2 forecast is $847K (12% YoY growth). The projection
shows confidence between $780K-$915K. Mountain bikes drive 45% of
revenue but show the most volatility.

What would you like to explore?
```

### Story 2: Understand the Drivers
> **As a** manager seeing a forecast
> **I want to** understand what's driving the numbers
> **So that** I can identify risks and opportunities

**Conversation:**
```
User: Why is May projected to dip?

Agent: May typically shows a seasonal dip in Mountain bike sales
(down 15% from April historically). This year's projection assumes
the pattern continues.

[Dashboard highlights Mountain bike trend]

However, your Road bikes show counter-seasonal strength in May.
Want me to model what happens if we shift marketing budget to Road?
```

### Story 3: Scenario Exploration
> **As a** manager planning for uncertainty
> **I want to** explore different scenarios
> **So that** I can prepare contingency plans

**Conversation:**
```
User: What if growth is only 5% instead of 12%?

Agent: At 5% growth, Q2 revenue would be ~$785K - that's $62K below
baseline. Let me show you this scenario.

[Dashboard updates to show "Conservative" scenario overlay]

This is within your confidence interval, so it's plausible. The
biggest risk factors:
- Mountain bike underperformance (35% probability based on history)
- Economic headwinds affecting discretionary purchases

Want me to show which categories to protect first in this scenario?
```

### Story 4: Strategic Recommendation
> **As a** manager who needs to make decisions
> **I want** specific recommendations based on the data
> **So that** I can take action, not just view charts

**Conversation:**
```
User: What should I actually DO to hit $900K?

Agent: To reach $900K (6% above baseline), here are three paths
ranked by feasibility:

1. **Accessories Push** (Recommended)
   - Increase accessories by 25% (+$30K)
   - Lowest risk: accessories have steadiest demand
   - Action: Bundle with bike purchases, promote standalone

2. **Road Bike Focus**
   - Increase Road by 12% (+$34K)
   - Medium risk: requires marketing shift
   - Action: Target commuter segment (growing 18% YoY)

3. **Price Optimization**
   - 4% price increase across categories
   - Highest risk: demand elasticity unknown
   - Action: Test in one region first

Want me to model any of these in detail?
```

### Story 5: Data Pipeline Awareness
> **As a** portfolio reviewer
> **I want to** see how data flows through the system
> **So that** I understand this is production-capable, not just a demo

**Dashboard includes:**
- Data freshness indicator ("Last updated: 2026-01-02")
- Pipeline status (Source → DB → Model → Dashboard)
- "Refresh forecast" capability (even if data is static)

**Conversation:**
```
User: How fresh is this data?

Agent: The forecast is based on data through December 2025.

The pipeline works like this:
1. Sales data loads from source (currently SQLite, designed for
   Snowflake/BigQuery)
2. ARIMA model retrains on new data
3. Forecasts update automatically
4. Dashboard reflects latest projections

In production, this would run daily/weekly based on data refresh
cadence. Want me to explain the architecture?
```

---

## 5. MVP Scope

### Phase 1: MVP (Portfolio-Ready Demo)

**Dashboard:**
- [ ] Revenue forecast chart (line + confidence interval)
- [ ] Category breakdown (stacked or faceted)
- [ ] Key metrics cards (total, YoY, risk indicator)
- [ ] Scenario toggle (Base / Optimistic / Conservative)
- [ ] Data freshness indicator

**Conversation:**
- [ ] Explain current forecast
- [ ] Answer "why" questions about drivers
- [ ] Compare scenarios
- [ ] Provide strategic recommendations
- [ ] Multi-turn context (follow-ups work)

**Data Pipeline:**
- [ ] SQLite → Forecast → Dashboard flow
- [ ] Demonstrate refresh capability
- [ ] Show pipeline architecture in UI

**Technical:**
- [ ] Streamlit dashboard
- [ ] LangGraph agent with tools
- [ ] Existing ARIMA forecasting
- [ ] Session-based conversation memory

**Out of Scope for MVP:**
- User authentication
- Multiple datasets
- Custom forecast parameters via UI
- PDF export
- Real data connectors (Snowflake, etc.)

### Phase 2: Enhanced Demo

- Multiple time horizons (Q, Y, custom)
- Compare multiple scenarios side-by-side
- Drill-down into specific categories
- Export conversation + charts to PDF
- "What happened vs forecast" retrospective

### Phase 3: Productization

- Multi-tenant with auth
- Data source connectors (Snowflake, BigQuery, APIs)
- Custom KPIs and metrics
- Scheduled forecasts and alerts
- Team collaboration

---

## 6. Success Metrics

### Portfolio Success Criteria

| Criteria | Target | Measurement |
|----------|--------|-------------|
| **Demonstrates strategy** | Reviewer says "this solves a real problem" | Feedback |
| **Demonstrates technology** | Clean architecture, proper patterns | Code review |
| **Demonstrates implementation** | Working end-to-end system | Live demo |
| **Demonstrates business value** | Clear path to ROI for user | Narrative |
| **Conversation quality** | Natural, helpful, accurate | Manual review |

### Product Success Criteria (if productized)

| Metric | Target |
|--------|--------|
| Time to first insight | < 30 seconds |
| Scenario comparison time | < 2 minutes |
| User returns within 7 days | > 50% |
| Forecast accuracy (backtested) | MAPE < 15% |

### Anti-Metrics

- Lines of code (less is better)
- Feature count (focused is better)
- Complexity (simple is better)

---

## 7. Technical Architecture

### Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| **UI** | Streamlit | Fast to build, Python-native, good for dashboards |
| **Agent** | LangGraph | Multi-turn conversation, tool use, state management |
| **LLM** | Claude (Anthropic) | Strong reasoning, good at structured output |
| **Forecasting** | sktime/ARIMA | Already built, proven |
| **Database** | SQLite | Already built, swappable for production |
| **Visualization** | Plotly or Plotnine | Interactive charts for Streamlit |

### Agent Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         LANGGRAPH AGENT                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  User Message                                                    │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────┐     ┌─────────────────────────────────────────┐    │
│  │ Router  │────▶│              TOOLS                       │    │
│  └─────────┘     │                                          │    │
│       │          │  • get_forecast(category, horizon)       │    │
│       │          │  • get_scenario(type)                    │    │
│       │          │  • get_drivers(metric)                   │    │
│       │          │  • compare_scenarios(a, b)               │    │
│       │          │  • get_recommendation(goal)              │    │
│       │          │  • update_dashboard(params)              │    │
│       │          │                                          │    │
│       │          └─────────────────────────────────────────┘    │
│       │                         │                                │
│       ▼                         ▼                                │
│  ┌──────────┐           ┌────────────┐                          │
│  │ Response │◀──────────│ Tool Results│                          │
│  │ Generator│           └────────────┘                          │
│  └──────────┘                                                    │
│       │                                                          │
│       ▼                                                          │
│  Response + Dashboard Update Instructions                        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Key Difference from Customer Analytics

| Aspect | Customer Analytics | Forecasting Agent |
|--------|-------------------|-------------------|
| Pattern | Plan-and-Execute pipeline | Conversational + Tool Use |
| State | Heavy (full plan, results) | Light (conversation, context) |
| Tools | Sequential pipeline | On-demand individual tools |
| Output | Single response | Response + dashboard updates |
| Memory | Session checkpoints | Conversation history |

---

## 8. Portfolio Narrative

### What This Demonstrates

**For Technical Reviewers:**
- LangGraph multi-turn conversation with tool use
- Dashboard + agent integration
- Clean separation of concerns
- Production-ready patterns (not just a notebook)

**For Business Reviewers:**
- Understanding of real business problems
- Translation of technology into business value
- Productization thinking (not just a demo)
- End-to-end capability

**For Strategy Reviewers:**
- Problem framing before solution
- User-centered design
- MVP thinking
- Clear roadmap

### The Story to Tell

> "I identified a gap between forecasting tools and strategic decision-making.
> Managers can see numbers but struggle to translate them into action.
>
> I designed a solution that combines visual dashboards with conversational AI,
> letting users explore scenarios through natural dialogue.
>
> I implemented it using LangGraph for the agent, Streamlit for the dashboard,
> and existing ARIMA models for forecasting.
>
> The result is a working system that demonstrates the full stack - from
> strategic problem identification through technical implementation to
> business value delivery."

---

## 9. Open Questions

1. **Streamlit vs other frameworks?**
   - Streamlit: Fast, Python-native, good enough for portfolio
   - Alternatives: Gradio, Panel, custom React

2. **How to handle dashboard updates from conversation?**
   - Option A: Agent returns structured "dashboard commands"
   - Option B: Streamlit session state updated by agent
   - Option C: Separate dashboard refresh mechanism

3. **Scenario definitions?**
   - Hard-coded (Base/Optimistic/Conservative)?
   - User-definable parameters?
   - AI-suggested based on context?

4. **LLM for agent?**
   - Claude (current default)
   - GPT-4
   - Smaller model for cost (Haiku for simple queries)?

---

## 10. PM Validation Checklist

- [x] Problem validated with clear value proposition
- [x] User personas defined (manager + portfolio reviewer)
- [x] Interaction model explicit: **Dashboard + Conversation**
- [x] Core user stories (5) with examples
- [x] MVP scope defined with phases
- [x] Success metrics defined
- [x] Technical architecture outlined
- [x] Portfolio narrative documented
- [ ] Open questions resolved
- [ ] Technical feasibility confirmed

**PM Status:** APPROVED for development planning

---

## 11. Next Steps

1. **Resolve open questions** (dashboard update mechanism, scenario definitions)
2. **Technical spike** - Streamlit + LangGraph integration proof-of-concept
3. **Tool design** - Define exact tool signatures for agent
4. **Council validation** - Run through Engineer, Security, etc. (now that PM approved)
5. **Implementation** - Build MVP
