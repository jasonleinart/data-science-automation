# Domain Expertise Council Validation

**Project:** Forecasting Strategy Agent
**Date:** 2026-01-02
**Status:** Pre-Development Validation

---

## Initiative Summary

**What:** Dashboard + conversational AI for time series forecasting and strategic scenario planning
**Users:** Business managers/owners (primary), portfolio reviewers (secondary)
**Data:** Bike sales data (existing), designed for future data source expansion
**Decisions:** Revenue planning, inventory decisions, marketing budget allocation
**Purpose:** Portfolio demonstration + productization foundation

---

## 0. Product Manager Assessment (Gate) ✅

**Status:** APPROVED (see PRODUCT-BRIEF.md)

| Criteria | Status | Notes |
|----------|--------|-------|
| Problem statement | ✅ | Gap between forecasts and strategic decisions |
| User definition | ✅ | Business manager + portfolio reviewer personas |
| Interaction model | ✅ | Dashboard + Conversation (explicit) |
| User stories | ✅ | 5 stories with example dialogues |
| MVP scope | ✅ | Clear Phase 1/2/3 separation |
| Success metrics | ✅ | Portfolio + product metrics defined |

**PM Verdict:** Approved to proceed to technical validation

---

## 1. Software Engineer Assessment

### Architecture ⚠️

- [x] System architecture defined (Dashboard + Agent + Tools)
- [x] State management strategy (LangGraph conversation state)
- [x] Data flow documented (SQLite → Forecast → Agent → Dashboard)
- [ ] **GAP:** Architecture diagram not yet created
- [ ] **GAP:** Failure modes not documented
- [ ] **GAP:** Dashboard ↔ Agent communication pattern not finalized

**Architecture Decision Needed:**
How does the agent update the dashboard?
- Option A: Agent returns structured "dashboard commands" → Streamlit parses
- Option B: Shared session state in Streamlit
- Option C: WebSocket/callback pattern

### Testing Strategy ⚠️

- [ ] **GAP:** Unit test strategy not defined
- [ ] **GAP:** Integration test strategy not defined
- [ ] **GAP:** LLM output testing approach not defined
- [ ] **GAP:** No test coverage target set

**Recommended Approach:**
- Unit tests for tools (forecast generation, data retrieval)
- Integration tests for agent + dashboard
- LLM output evaluation using rubric-based scoring
- Coverage target: 80% for tools, manual review for agent

### Observability ⚠️

- [x] LangSmith available for LLM tracing
- [ ] **GAP:** Metrics not specified (latency, tokens, cost)
- [ ] **GAP:** Dashboard metrics not defined
- [ ] **GAP:** No alerting strategy

### Operations ✅ (Portfolio Context)

For portfolio demonstration, operational concerns are lower priority:
- [x] Local deployment acceptable for MVP
- [x] No production scaling requirements
- [ ] **NOTE:** Productization would require proper deployment strategy

### Dependencies ✅

- [x] LangGraph (proven in customer-analytics)
- [x] Streamlit (well-documented, stable)
- [x] sktime/ARIMA (already implemented)
- [x] Claude API (proven)
- [ ] **GAP:** Fallback if Claude unavailable not defined

### LangGraph-Specific ✅

- [x] Single agent with tools (simpler than customer-analytics)
- [x] Conversational pattern (not plan-and-execute)
- [x] Tool use for forecasting operations
- [ ] **GAP:** Maximum conversation length not defined
- [ ] **GAP:** Token budget per session not set

**Engineer Red Flags Triggered:**
- No architecture diagram (Medium)
- No testing strategy (Medium - portfolio context reduces severity)
- Dashboard-agent integration not finalized (Medium)

**Action Items:**
1. Create architecture diagram
2. Finalize dashboard ↔ agent communication pattern
3. Define basic testing strategy for tools
4. Set token budget per conversation

**Engineer Verdict:** ⚠️ CONDITIONAL - Resolve architecture decision before development

---

## 2. Data Scientist Assessment

### Data Quality ✅

- [x] Data source documented (bike_orders_database.sqlite)
- [x] Data already validated in existing pipeline
- [x] Data dictionary exists in course materials
- [x] Data freshness: Static for portfolio (acceptable)
- [ ] **NOTE:** Production would need data refresh strategy

### Bias & Fairness ✅ (Low Risk)

- [x] No protected attributes in forecasting use case
- [x] No individual-level decisions (aggregate forecasts only)
- [x] No fairness metrics needed for time series forecasting
- [x] Risk: Low - business metrics, not human impact

### Model Selection ✅

- [x] ARIMA via AutoARIMA (already implemented)
- [x] Model selection rationale documented (automated, proven)
- [x] Confidence intervals included
- [x] Appropriate complexity for portfolio demonstration

### Evaluation Methodology ⚠️

- [x] MAPE/MAE available for forecast accuracy
- [ ] **GAP:** Backtesting not systematically done
- [ ] **GAP:** LLM response quality evaluation not defined
- [ ] **GAP:** No baseline comparison defined

**Recommended Approach:**
- Backtest ARIMA on historical data (train/test split)
- Manual evaluation of LLM responses for accuracy/relevance
- Baseline: Naive forecast (last period repeated)

### Drift & Monitoring ⚠️

- [ ] **GAP:** No drift detection for static data
- [ ] **NOTE:** Production would need forecast accuracy monitoring
- [x] Acceptable for portfolio (static data)

**Data Scientist Red Flags Triggered:**
- No systematic backtesting (Low - portfolio context)
- No LLM evaluation methodology (Medium)

**Action Items:**
1. Run basic backtest on ARIMA to document accuracy
2. Define manual evaluation criteria for LLM responses
3. Document forecast accuracy metrics in dashboard

**Data Scientist Verdict:** ⚠️ CONDITIONAL - Add basic backtesting before demo

---

## 3. AI Governance Officer Assessment

### Risk Classification ✅

- [x] **Risk Tier:** GREEN (Low Risk)
  - No PII involved
  - No automated decisions (advisory only)
  - User makes all final decisions
  - Business metrics, not human impact
- [x] Data sensitivity: Internal business data only
- [x] Autonomy level: Human-in-the-loop (recommendations only)

### 12 Key Questions

| Q | Question | Status | Notes |
|---|----------|--------|-------|
| 1 | Data quality and rights | ✅ | Own data, course dataset |
| 2 | Bias testing | ✅ | N/A for aggregate forecasting |
| 3 | Explainability | ✅ | Agent explains reasoning |
| 4 | Accuracy metrics | ⚠️ | Need to document MAPE |
| 5 | Human impact | ✅ | Advisory only, no job displacement |
| 6 | Environmental impact | ✅ | Minimal (local, occasional API calls) |
| 7 | Oversight mechanism | ✅ | User reviews all recommendations |
| 8 | Security | ⚠️ | See Security section |
| 9 | Compliance | ✅ | No regulatory requirements for portfolio |
| 10 | User disclosure | ✅ | Obvious AI interaction (chat interface) |
| 11 | Feedback process | ⚠️ | Not yet designed |
| 12 | Monitoring | ⚠️ | Not needed for portfolio, needed for production |

### Accountability ✅

- [x] System owner: You (portfolio project)
- [x] Kill switch: Close the app
- [x] No high-stakes decisions requiring escalation

### Audit ⚠️

- [ ] **GAP:** Conversation logging not specified
- [ ] **GAP:** Retention policy not defined
- [x] LangSmith provides tracing if configured

**Governance Red Flags Triggered:**
- None critical for portfolio context

**Action Items:**
1. Document forecast accuracy (Q4)
2. Design simple feedback mechanism (Q11)
3. Consider conversation logging for demo purposes

**Governance Verdict:** ✅ APPROVED (Low risk, portfolio context)

---

## 4. Business Analyst Assessment

### Problem Definition ✅

- [x] Problem clear: Bridge between forecasts and strategic decisions
- [x] Users defined: Business managers, portfolio reviewers
- [x] Current state: Forecasts exist but lack strategic dialogue
- [x] Why now: LLMs enable conversational exploration

### Business Value ✅ (Portfolio Context)

Portfolio Value:
- [x] Demonstrates end-to-end capabilities
- [x] Shows strategy + technology + implementation
- [x] Differentiator: Dashboard + conversation (not just chat)

Productization Value (future):
- [ ] **NOTE:** ROI not quantified (appropriate for portfolio)
- [ ] **NOTE:** Pricing model not defined (future)

### Stakeholder Analysis ✅

- [x] Primary: You (builder)
- [x] Secondary: Portfolio reviewers (hiring managers, clients)
- [x] No conflicting stakeholders

### Success Metrics ✅

Portfolio metrics defined:
- [x] Demonstrates strategic thinking
- [x] Working end-to-end system
- [x] Clean architecture
- [x] Clear productization path

### Process Integration ✅

- [x] Standalone system (no integration required)
- [x] Uses existing forecasting pipeline

**Business Analyst Red Flags Triggered:**
- None for portfolio context

**Action Items:**
None critical

**Business Analyst Verdict:** ✅ APPROVED

---

## 5. Security Engineer Assessment

### Threat Modeling ⚠️

**Assets:**
- Bike sales data (low sensitivity)
- API keys (Claude)
- Forecast models (low sensitivity)

**Threat Actors (Portfolio Context):**
- Minimal - local deployment, single user

**AI-Specific Threats:**
- [ ] **GAP:** Prompt injection mitigation not specified
- [x] Data exfiltration: Low risk (no sensitive data)
- [x] Model extraction: Low risk (using public API)

### Access Control ✅ (Portfolio Context)

- [x] Single user, no authentication needed for MVP
- [x] Local deployment
- [ ] **NOTE:** Production would need auth

### Data Protection ✅

- [x] No PII
- [x] Business data only
- [x] Local storage (SQLite)
- [x] API calls to Claude (standard security)

### API & Integration Security ⚠️

- [x] Claude API key management: Environment variable
- [ ] **GAP:** Key rotation not addressed (acceptable for portfolio)
- [ ] **GAP:** Rate limiting on user input not specified

### Prompt Injection ⚠️

- [ ] **GAP:** Input sanitization not specified
- [ ] **GAP:** System prompt protection not addressed
- [x] Low risk: No sensitive data to exfiltrate
- [x] Low risk: Tools are read-only (forecasts, not actions)

**Mitigation for MVP:**
- Tools are read-only (can't modify data)
- No sensitive data in responses
- Basic input length limits

**Security Red Flags Triggered:**
- No prompt injection mitigation (Low - read-only tools, no sensitive data)

**Action Items:**
1. Store API key in environment variable
2. Add basic input length limit
3. Document that tools are read-only

**Security Verdict:** ✅ APPROVED (Low risk portfolio context)

---

## 6. UX / Human Factors Assessment

### Mental Models ✅

- [x] User expectations documented in user stories
- [x] AI capabilities defined (forecasting, scenarios, recommendations)
- [x] Limitations acknowledged (static data, ARIMA only)
- [ ] **GAP:** Onboarding not designed

### Trust Calibration ✅

- [x] Confidence intervals shown in forecasts
- [x] Agent explains reasoning
- [x] User makes all decisions (recommendations only)
- [ ] **GAP:** What happens when forecast is wrong not addressed

### Transparency ✅

- [x] AI involvement obvious (chat interface)
- [x] Agent explains its process
- [x] Forecast methodology visible

### Interaction Design ⚠️

- [x] Dashboard + conversation model defined
- [x] User can ask follow-ups
- [ ] **GAP:** Error handling UX not designed
- [ ] **GAP:** Loading states not specified
- [ ] **GAP:** How agent updates dashboard not finalized

### Feedback & Control ⚠️

- [x] User can ask clarifying questions
- [x] User can explore alternative scenarios
- [ ] **GAP:** Explicit feedback mechanism not designed
- [ ] **GAP:** "Was this helpful?" not included

**UX Red Flags Triggered:**
- Dashboard-agent interaction not fully designed (Medium)
- Error handling not designed (Low)

**Action Items:**
1. Design loading states for agent responses
2. Design error handling messages
3. Add simple feedback mechanism (thumbs up/down)
4. Finalize dashboard update interaction

**UX Verdict:** ⚠️ CONDITIONAL - Finalize interaction design before development

---

## Gap Summary

### Critical Gaps (Must Address Before Development)

| Gap | Owner | Priority | Resolution |
|-----|-------|----------|------------|
| Dashboard ↔ Agent communication pattern | Engineer | P0 | Technical spike to validate |

### High Priority Gaps (Address During Development)

| Gap | Owner | Priority |
|-----|-------|----------|
| Architecture diagram | Engineer | P1 |
| Testing strategy for tools | Engineer | P1 |
| Basic backtesting of ARIMA | Data Scientist | P1 |
| Interaction design (loading, errors) | UX | P1 |

### Medium Priority Gaps (Address Before Demo)

| Gap | Owner | Priority |
|-----|-------|----------|
| LLM response evaluation criteria | Data Scientist | P2 |
| Feedback mechanism | UX + Governance | P2 |
| Token budget per conversation | Engineer | P2 |
| Input validation / length limits | Security | P2 |

### Low Priority / Deferred (Production Only)

| Gap | Owner | Notes |
|-----|-------|-------|
| Authentication | Security | Not needed for portfolio |
| Drift monitoring | Data Scientist | Static data for MVP |
| Full observability | Engineer | LangSmith sufficient for portfolio |
| Deployment strategy | Engineer | Local deployment acceptable |

---

## Validation Decision

### Recommendation: ✅ **APPROVED WITH CONDITIONS**

The Forecasting Strategy Agent is approved for development with the following conditions:

**Before Development Begins:**
1. ✅ Technical spike: Validate Streamlit + LangGraph integration
2. ✅ Finalize dashboard ↔ agent communication pattern

**During Development:**
3. Create architecture diagram
4. Run basic ARIMA backtest
5. Design loading states and error handling

**Before Demo:**
6. Add simple feedback mechanism
7. Document forecast accuracy
8. Test with representative scenarios

---

## Sign-Off

| Role | Status | Notes |
|------|--------|-------|
| Product Manager | ✅ Approved | Product definition complete |
| Software Engineer | ⚠️ Conditional | Need technical spike first |
| Data Scientist | ⚠️ Conditional | Need basic backtesting |
| AI Governance | ✅ Approved | Low risk |
| Business Analyst | ✅ Approved | Clear portfolio value |
| Security Engineer | ✅ Approved | Low risk, read-only tools |
| UX / Human Factors | ⚠️ Conditional | Finalize interaction design |

---

## Next Steps

1. **Technical Spike (2-4 hours)**
   - Validate Streamlit + LangGraph integration
   - Test dashboard update pattern
   - Confirm feasibility

2. **Architecture Finalization**
   - Create architecture diagram
   - Document tool signatures
   - Define state management

3. **Development**
   - Build MVP per PRODUCT-BRIEF.md scope

4. **Council Re-validation**
   - Quick check before demo
   - Ensure gaps addressed
