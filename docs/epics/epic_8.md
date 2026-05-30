# Epic 8: Self-Directed Mastery Suite & Opt-In Peer Modules

---

# 1. Epic Overview

## 1.1 Summary
Epic 8 delivers the final student-focused learning layer of the Aether_learn platform. It enables students to independently strengthen their understanding through private practice environments and collaborative peer learning spaces.

The Epic introduces two primary systems:

1. **Self-Directed Mock Quiz Module**
2. **Collaborative Peer Study Rooms**

The goal is to move students beyond teacher-assigned assessments into continuous, self-directed mastery workflows. Students can generate unlimited private quizzes from course materials without affecting official grades, while also participating in secure, opt-in peer study environments that comply with institutional privacy standards and FERPA regulations.

---

# 2. Goals & Objectives

## 2.1 Independent Study Enablement
Allow students to:
- Generate unlimited practice assessments
- Identify personal weak areas
- Learn through low-stakes repetition

## 2.2 Collaborative Learning
Provide secure peer study spaces where students can:
- Share study materials
- Collaborate on revision
- Participate in gamified learning loops

## 2.3 Privacy & Academic Isolation
Ensure complete separation between:
- Private practice activities
- Official institutional grading systems

while maintaining FERPA-compliant anonymity protections.

---

# 3. Target User Personas

## 3.1 Student

### Persona
**Liam Chen**

Primary daily user of this Epic. Requires a safe environment for unlimited self-testing and collaborative exam preparation.

### Core Needs
- Generate practice quizzes from course materials
- Study without grade pressure
- Track personal mastery privately
- Collaborate with classmates securely

---

## 3.2 Faculty / Educator

### Persona
**Dr. Evelyn Vance**

Indirect beneficiary of the system. Uses the platform to encourage independent learning without increasing administrative workload.

### Core Needs
- Encourage student self-study
- Improve course engagement
- Reduce manual quiz creation burden

---

## 3.3 System Administrator

### Persona
**Sarah Jenkins**

Responsible for enforcing privacy, permission isolation, and cohort anonymity controls.

### Core Needs
- Prevent leakage between practice and official academic records
- Enforce FERPA compliance
- Restrict unsafe leaderboard exposure in small classes

---

# 4. User Stories

- **As a Student,** I want to generate private mock quizzes from selected course chapters so that I can test my understanding before exams.

- **As a Student,** I want my practice quiz attempts hidden from professors so that I can learn safely without affecting official grades.

- **As a Student,** I want to join collaborative peer study rooms so that I can revise and share learning materials with classmates.

- **As a System Administrator,** I want leaderboard systems automatically disabled in very small class groups so that student identities remain protected.

---

# 5. Functional Requirements

# 5.1 Self-Directed Mock Quiz Module

## 5.1.1 Vector-Targeted Quiz Generator
Students must be able to generate quizzes from specific course materials and subtopics.

### Requirements
- Allow students to:
  - Select uploaded handouts
  - Select chapters or topic sections
  - Generate targeted practice quizzes
- Query vectorized document chunks directly
- Support:
  - Multiple Choice questions
  - True/False questions

### Constraints
- Generated quizzes remain private to the student
- Practice assessments do not affect institutional grading systems

---

## 5.1.2 Isolated Performance Sandbox
All mock quiz data must remain completely separated from formal course grading infrastructure.

### Requirements
- Store practice quiz attempts in isolated database tables
- Prevent practice data from merging with:
  - Official grade books
  - Faculty analytics systems
  - Institutional assessment records
- Restrict faculty access to private practice data entirely

---

## 5.1.3 Private Mastery Dashboard
Students must receive a personal analytics dashboard showing private learning progress.

### Features
- Topic mastery tracking
- Progress visualization
- Performance trends across subjects
- Personal study analytics

### Data Requirements
- Securely indexed under the student's `matric_number`
- Visible only to the owning student account

---

# 5.2 Collaborative Peer Study Rooms

## 5.2.1 Peer Study Room Provisioning
Students enrolled in the same course must be able to create or join authenticated study spaces.

### Requirements
- Validate enrollment through the `Enrollments` junction table
- Restrict rooms to the associated `course_id`
- Support:
  - Room creation
  - Room joining
  - Private collaborative spaces

---

## 5.2.2 Peer Resource Sharing
Students must be able to share self-created learning materials inside study rooms.

### Supported Content
- Study guides
- Flashcard decks
- Notes and summaries

### Restrictions
Students cannot share:
- Official teacher quiz banks
- Restricted faculty materials
- Locked assessment assets

---

# 5.3 Gamification & Anonymity Controls

## 5.3.1 Opt-In Peer Leaderboards
The platform must provide anonymous leaderboard systems inside study rooms.

### Ranking Metrics
- Mock quiz streaks
- Flashcard review consistency
- Total study time

---

## 5.3.2 Consent-Based Identity Visibility
Student identities must remain anonymous by default.

### Default Display Format
```text
Anonymous User [Random String]
```

### Requirements
- Require explicit opt-in consent before revealing:
  - Initials
  - Profile identifiers
  - Display names
- Allow students to toggle visibility preferences at any time

---

## 5.3.3 Small-Cohort Protection Rules
Leaderboard systems must automatically disable in small class groups.

### Requirements
- Deactivate rank-based systems for courses with fewer than **15 enrolled students**
- Prevent identity deduction through ranking visibility

---

# 6. Definition of Done (DoD)

Epic 8 is considered complete when all security, privacy, functionality, accessibility, and performance requirements are validated.

---

# 6.1 Data Isolation & Security

### Requirements
- Verification scripts confirm mock quiz data writes exclusively to isolated sandbox tables
- Faculty accounts are blocked from querying private practice data
- Audit logs confirm leaderboard anonymization is enabled by default
- Permission systems enforce strict access boundaries

---

# 6.2 Frontend Experience & Accessibility

### Requirements
- Mock quiz interfaces are fully responsive across:
  - Mobile
  - Tablet
  - Desktop
- Students can select specific handout sections smoothly
- Question rendering performs consistently across devices
- Interfaces comply with **WCAG 2.1 Level AA**

### Accessibility Focus Areas
- Keyboard navigation
- Focus visibility
- Accessible contrast ratios
- Flashcard interaction accessibility

---

# 6.3 Performance Benchmarks

### Quiz Generation Performance
Custom quizzes generated from a selected 50-page document must complete in:

:contentReference[oaicite:0]{index=0}

### Leaderboard Performance
- Shared leaderboard recalculations must complete with:
  - Cache latency below **500ms**
- Background updates must not introduce visible UI lag during simultaneous usage

---

# 7. Dependencies

## Internal Dependencies

Epic 8 depends on the following platform systems:

| Dependency | Purpose |
|---|---|
| Epic 1: Core Cloud Infrastructure | Authentication, permissions, and access control |
| Epic 3: Smart Document Ingestion | Vectorized content chunk generation |
| Epic 4: Faculty Assessment Suite | Shared quiz rendering infrastructure |

---

# 8. Success Metrics (KPIs)

| KPI | Target |
|---|---|
| Platform Engagement (DAU/MAU) | Greater than 42% during examination preparation periods |
| FERPA & Privacy Integrity | Zero identity leakage or anonymity violations |
| Mock Quiz Generation Speed | 95th percentile generation time under 5 seconds |

---

# 9. Out of Scope

The following features are excluded from Epic 8 implementation.

## Not Included in This Phase
- Real-time chat systems
- WebSocket-based live collaboration
- Video/audio study rooms
- Cross-course global leaderboards
- Campus-wide competitive rankings
- Peer grading of official assignments
- Student grading or commenting on institutional exams

These capabilities are reserved for future platform phases.

---