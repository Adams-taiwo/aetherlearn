# Epic 4: Faculty Assessment & Hybrid Grading Suite

---

# 1. Epic Overview

## 1.1 Summary
Epic 4 delivers Aether_learn’s core assessment and grading infrastructure. It enables faculty to generate, review, publish, and grade quizzes using AI-assisted workflows while maintaining full academic oversight and grading control.

The Epic builds directly on the document ingestion and vector-processing systems developed in Epic 3. Using semantic context from uploaded learning materials, the platform generates highly relevant assessment questions and assists faculty with grading workflows.

To preserve grading reliability and institutional trust, the system uses a hybrid evaluation model:
- Objective questions are graded automatically
- Short-answer responses receive AI-assisted grading recommendations
- Faculty retain full authority through manual override controls

---

# 2. Goals & Objectives

## 2.1 Faculty Productivity
Reduce assessment preparation and grading workload through:
- AI-generated question pools
- Automated objective grading
- AI-assisted short-answer evaluation

---

## 2.2 Academic Reliability
Ensure all AI-generated assessments and grading outputs remain:
- Reviewable
- Editable
- Auditable
- Human-controlled

---

## 2.3 Student Assessment Experience
Provide students with:
- Stable quiz delivery
- Timed examination support
- Transparent grading feedback
- Reliable submission workflows

---

# 3. Target User Personas

## 3.1 Faculty / Educator

### Persona
**Dr. Evelyn Vance**

A professor managing large lecture-based courses who needs to rapidly create quizzes and efficiently review hundreds of student submissions.

### Primary Needs
- Generate weekly quizzes from uploaded materials
- Edit AI-generated questions before publishing
- Review AI-assisted grading suggestions
- Override grading decisions instantly
- Reduce manual grading effort

---

## 3.2 Student

### Persona
**Liam Chen**

A university student who depends on a clean and reliable quiz environment to complete course assessments.

### Primary Needs
- Timed assessment experience
- Stable submission workflow
- Immediate objective grading results
- Clear explanation for short-answer grading outcomes

---

## 3.3 System Administrator

### Persona
**Sarah Jenkins**

An institutional administrator responsible for compliance, auditability, and system integrity.

### Primary Needs
- Audit tracking for grading changes
- Traceable grade modifications
- Secure identity-linked grading records
- Immutable system logs

---

# 4. User Stories

## Faculty Stories
- As a faculty member, I want the platform to automatically generate quiz questions from uploaded handouts so that I can create assessments quickly.
- As a faculty member, I want a staging workspace where I can review, edit, or remove AI-generated questions before students can access them.
- As a faculty member, I want AI-assisted grading suggestions for short-answer responses so that I can grade subjective assessments faster.
- As a faculty member, I want to override AI-generated grades instantly so that my grading decisions immediately update the grade book.

---

## Student Stories
- As a student, I want a stable, timed, distraction-free quiz interface so that I can complete assessments without technical interruptions.
- As a student, I want transparent grading explanations for short-answer responses so that I understand how my answers were evaluated.

---

# 5. Functional Requirements

# 5.1 AI Quiz & Question Generation

## 5.1.1 Contextual Question Generation Engine
The system generates quiz questions using semantic context retrieved from vectorized course materials linked to a `material_id`.

### Supported Question Types
- Multiple Choice
- True/False

### Requirements
- Questions must be contextually aligned with uploaded handouts
- Generated pools must contain **20–30 questions**
- AI prompts must use vector-space semantic chunks from course materials

---

## 5.1.2 Difficulty Classification
Generated questions must be automatically categorized by difficulty.

### Difficulty Levels
- EASY
- MEDIUM
- HARD

### Classification Inputs
Difficulty estimation should consider:
- Conceptual complexity
- Reasoning depth
- Abstractness of source material

---

## 5.1.3 Faculty Review & Staging Workspace
All generated questions must enter a draft staging environment before publication.

### Requirements
Faculty must be able to:
- Edit question text
- Modify distractor answers
- Adjust point values
- Delete questions
- Approve questions for publishing

### Publishing Constraint
No generated question can become visible to students until the professor explicitly selects:

`Approve & Publish`

### Database Requirement
Approved questions are persisted to the `question_banks` table.

---

# 5.2 Quiz Deployment & Student Examination Workspace

## 5.2.1 Quiz Deployment Scheduler
Faculty must be able to configure quiz delivery settings.

### Configuration Options
- Bind quiz to a `course_id`
- Set opening date/time
- Set closing date/time
- Configure hard time limits
- Enable question randomization

### Example Time Limit
- 45-minute timed quiz

---

## 5.2.2 Timed Quiz Execution Client
Students must receive a focused and stable assessment environment.

### Requirements
- Questions rendered one at a time
- Real-time countdown timer
- Secure background heartbeat validation
- Automatic submission when time expires

:contentReference[oaicite:0]{index=0}

### Auto-Submission Requirement
The system must immediately submit all active quiz responses once the timer reaches zero.

---

# 5.3 Hybrid Grading Engine

## 5.3.1 Automatic Objective Grading
The platform automatically grades:
- Multiple Choice
- True/False

### Requirements
- Scores written immediately to the `individual_grades` table
- Scores linked to the student’s `user_id`
- Results available instantly after submission

---


# 5.4 Manual Grade Override & Gradebook Synchronization

## 5.4.1 Faculty Override Controls
The grading interface must display:
- Editable score field
- Explicit “Override” action
- Original AI score reference

### Requirements
Faculty must be able to:
- Replace AI-generated scores
- Save manual grading decisions instantly

---

## 5.4.2 Grade Cascade Recalculation
When a manual override occurs, the system must automatically:
- Update the `individual_grades` record
- Recalculate class averages
- Refresh student progression metrics
- Update analytics dashboards
- Create an immutable audit log entry

---

# 6. Definition of Done (DoD)

# 6.1 Question Staging & Editing
The Epic is complete when:
- AI-generated questions remain hidden until explicitly published
- Faculty edits persist correctly in the `question_banks` table
- Inline editing works without truncation or formatting loss

---

# 6.2 Grading Integrity
The Epic is complete when:
- Manual overrides correctly replace AI-generated scores
- Updated grades persist in the `individual_grades` table
- Semantic grading logs store:
  - AI reasoning output
  - Score calculations
  - Evaluation metadata

---

# 6.3 Performance Benchmarks
The Epic is complete when:
- A professor can:
  - Upload a handout
  - Generate 20 questions
  - Edit 2 questions
  - Publish a quiz

within **3 minutes total workflow time**

- Quiz submission database writes complete in:
  - **Under 200ms**
  - Even under concurrent load conditions

---

# 6.4 Security & Audit Logging
The Epic is complete when every manual grading adjustment creates a permanent audit log containing:
- `faculty_id`
- `student_id`
- `quiz_id`
- `original_score`
- `new_score`
- Timestamp metadata

---

# 7. Dependencies

## Internal Dependencies
Requires completion of:

**Epic 3 — Smart Document Ingestion & AI Processing Engine**

### Required Components
- Vector-space document structures
- Semantic text chunking
- Stable `material_id` mappings
- AI processing pipelines

---

## External Dependencies
Cloud LLM providers must support:
- Stable API throughput
- Sufficient rate limits
- Low-latency generation
- Reliable batch-processing performance

---

# 8. Success Metrics (KPIs)

| KPI | Goal | Target |
|---|---|---|
| Assessment Creation Velocity | Reduce faculty setup time | Under 3 minutes |
| Quiz Completion Reliability | Successful quiz submissions | Greater than 90% |
| Grading Efficiency Gain | Reduce short-answer grading time | Greater than 60% reduction |
| Quiz Stability | Prevent failed or hanging sessions | Zero critical heartbeat failures |
| Faculty Satisfaction | Confidence in AI-assisted grading | High approval and override usability |

---

# 9. Security & Compliance Requirements

## Auditability
All grading changes must be:
- Immutable
- Traceable
- Identity-linked

---

## Data Integrity
All grading actions must maintain:
- Referential database consistency
- Accurate gradebook synchronization
- Atomic update operations

---

## Privacy
Student grading data must remain:
- Institutionally protected
- Access-controlled
- FERPA-compliant

---

# 10. Out of Scope

The following features are explicitly excluded from Epic 4:

## Analytics & Trend Intelligence
- Blindspot analytics
- Conceptual trend analysis
- Student risk scoring

(Handled in Epic 5)

---

## Student Practice Quiz System
- Self-directed mock quizzes
- Independent practice assessments
- Non-graded learning quizzes

(Handled in Epic 8)

---

## Advanced Proctoring & Anti-Cheating Systems
Not included in MVP:
- Webcam monitoring
- Browser lockdown enforcement
- Copy/paste tracking
- External proctoring integrations

The MVP assumes a standard browser-based testing environment.

---