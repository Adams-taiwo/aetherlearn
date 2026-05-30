# Epic 5: Class Analytics & Predictive Risk Matrix

---

# 1. Epic Overview

## 1.1 Summary
Epic 5 delivers the analytics and predictive intelligence layer of the Aether_learn platform. The Epic transforms raw classroom interaction and assessment data into actionable insights for educators while providing an early-warning framework for identifying academically at-risk students.

The system focuses on two major capabilities:

1. **Class Blindspot Analytics Matrix**
2. **Predictive Early Warning System (EWS)**

Instead of only displaying grades, the platform identifies *why* students struggle by linking quiz errors back to specific handout sections and vectorized content chunks. Simultaneously, the platform monitors engagement telemetry such as reading activity, quiz trends, and spaced repetition compliance to identify students who may require academic intervention before major examinations.

---

# 2. Goals & Objectives

## 2.1 Faculty Insight Optimization
Enable educators to quickly identify:
- Weak concepts
- Frequently misunderstood lecture sections
- Topic-specific learning gaps across large classes

## 2.2 Early Academic Intervention
Detect declining engagement and performance trends early enough for instructors to intervene proactively.

## 2.3 Privacy-Compliant Analytics
Ensure all predictive and comparative analytics strictly comply with:
- FERPA privacy requirements
- Cohort anonymity rules
- Secure internal data isolation standards

---

# 3. Target User Personas

## 3.1 Faculty / Educator

### Persona
**Dr. Evelyn Vance**

Primary user of the analytics dashboard. Uses classroom insights to dynamically adjust lecture plans and improve student comprehension across large lecture tracks.

### Core Needs
- Identify weak concepts quickly
- Monitor student engagement trends
- Detect at-risk students early
- Filter performance by topic mastery

---

## 3.2 Student

### Persona
**Liam Chen**

Indirect beneficiary of the system. While students do not access faculty risk dashboards, they benefit from timely instructor intervention and personalized academic support.

### Core Needs
- Receive support before major academic decline
- Benefit from targeted remediation and review materials

---

## 3.3 System Administrator

### Persona
**Sarah Jenkins**

Responsible for ensuring data handling, compliance, and anonymity enforcement across analytics systems.

### Core Needs
- Maintain FERPA compliance
- Prevent student identity exposure
- Enforce cohort anonymity rules

---

# 4. User Stories

- **As a Faculty Member,** I want to view aggregated quiz mistakes linked directly to lecture materials so that I can identify where students are struggling most.

- **As a Faculty Member,** I want to receive alerts when student engagement or assessment trends fall significantly below class averages so that I can intervene before exam failure occurs.

- **As a Faculty Member,** I want to filter analytics by topic mastery thresholds so that I can group students requiring supplementary learning support.

- **As a System Administrator,** I want student identities masked in collective analytics so that the platform remains compliant with educational privacy regulations.

---

# 5. Functional Requirements

# 5.1 Class Blindspot Analytics Matrix

## 5.1.1 Semantic Error Aggregation Engine
The platform must track incorrect quiz responses and map them back to their source learning material.

### Requirements
- Monitor:
  - Incorrect multiple-choice selections
  - Incorrect true/false responses
  - Short-answer grading outcomes
- Cross-reference:
  - `material_id`
  - Associated vector chunk metadata
- Increment error frequencies for affected text sections automatically

---

## 5.1.2 Structural Deficit Visualization Dashboard
The system must provide a visual analytics dashboard highlighting weak learning areas.

### Requirements
- Highlight lecture sections where student failure rates exceed **35%**
- Support visual mapping to:
  - Pages
  - Paragraphs
  - Topics
  - Handout sections
- Present aggregated class-level performance distributions

---

## 5.1.3 Lecture Adjustment Recommendations
The dashboard must generate actionable instructional recommendations based on detected blindspots.

### Example Prompt
> "38% of your class struggled with concepts from Page 14 of Handout 2. Push a review flashcard pack?"

### Requirements
- Generate context-aware intervention suggestions
- Allow quick actions directly from analytics panels
- Link recommendations to remediation assets

---

# 5.2 Predictive Early Warning System (EWS)

## 5.2.1 Student Telemetry Logger
The platform must continuously monitor student learning engagement without affecting interface performance.

### Tracked Metrics

#### Time-on-Material Delta
Track changes in reading duration across rolling 7-day windows.

#### Spaced Repetition Compliance
Measure:
- Missed flashcard sessions
- Delayed review cycles
- Study consistency patterns

#### Assessment Velocity
Calculate trends across:
- Mock quiz scores
- Formal assessment performance
- Consecutive score trajectories

---

## 5.2.2 Anonymized Deviation Tracking
A scheduled analytics process must compare student telemetry against course-wide baselines.

### Requirements
- Run automated cron-based calculations
- Compute deviation from class averages
- Maintain anonymized analytical processing

---

## 5.2.3 At-Risk Student Flagging
Students must be flagged when performance or engagement metrics fall significantly below class norms.

### Risk Threshold

:contentReference[oaicite:0]{index=0}

### Requirements
- Trigger faculty dashboard alerts automatically
- Surface risk indicators without exposing unnecessary student data
- Support early academic intervention workflows

---

# 5.3 Data Privacy & Cohort Isolation

## 5.3.1 FERPA Grade Isolation Protocols
Predictive analytics must operate entirely through secure internal relational lookups.

### Requirements
- Prevent direct exposure of:
  - Student PII
  - Raw grading matrices
  - Identity-linked telemetry streams
- Block sensitive analytics data from client-side logging systems

---

## 5.3.2 Small-Cohort Anonymity Rules
Comparative visualizations must automatically deactivate for small classes.

### Requirements
- Disable rank-based charts for cohorts with fewer than **15 active students**
- Prevent indirect student identification through elimination patterns

---

# 6. Definition of Done (DoD)

Epic 5 is considered complete when all functional, analytical, accessibility, compliance, and performance requirements are validated.

---

# 6.1 Analytical Accuracy

### Requirements
- Automated tests confirm incorrect quiz responses correctly increment associated text chunk error counters
- Statistical pipelines correctly identify artificially degraded student engagement profiles
- Predictive models process telemetry without calculation failures

---

# 6.2 Interface & Accessibility

### Requirements
- Faculty dashboards clearly render:
  - Error distributions
  - Risk indicators
  - Topic-level analytics
- Charts and data tables comply with **WCAG 2.1 Level AA**
- Interfaces support:
  - Keyboard navigation
  - Screen readers
  - Accessible labeling

---

# 6.3 Privacy & Compliance Validation

### Requirements
- Cohorts with fewer than 15 students automatically disable comparative ranking features
- Security audits confirm:
  - No unencrypted grading data is logged
  - No clear student PII leaks into analytics systems

---

# 6.4 Performance Targets

### Requirements
- Blindspot reports for classes of up to **500 students** render in **under 1.5 seconds**
- Dashboard analytics views support courses with up to **1,000 enrolled students**

---

# 7. Dependencies

## Internal Dependencies

Epic 5 depends on the following platform components:

| Dependency | Purpose |
|---|---|
| Epic 1: Core Infrastructure | User, course, and relational data access |
| Epic 3: Ingestion Engine | Material chunking and vector mappings |
| Epic 4: Faculty Assessment Suite | Quiz results and grading telemetry |

---

# 8. Success Metrics (KPIs)

| KPI | Target |
|---|---|
| Prediction Precision Rate | Greater than 95% accuracy in identifying performance decline patterns |
| Dashboard Render Speed | Under 1.5 seconds for courses with up to 1,000 students |
| Pedagogical Impact | Greater than 30% improvement in follow-up quiz performance after instructor intervention |

---

# 9. Out of Scope

The following features are explicitly excluded from Epic 5 implementation:

## Not Included in This Phase
- Automated email outreach to flagged students
- Push notifications informing students they are at risk
- University-wide accreditation reporting
- Cross-department administrative compliance exports
- Dean-level institutional reporting dashboards

These features are reserved for future platform phases.

---