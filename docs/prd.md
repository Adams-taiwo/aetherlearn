# Product Requirements Document (PRD)

# Aether_learn
**Version:** 1.0  
**Status:** Official Baseline  
**Author:** Product Owner / Product Manager  
**Date:** May 2026  

---

# 1. Product Overview

## 1.1 Product Summary
Aether_learn is an AI-powered study companion and classroom optimization platform designed for higher education institutions. The platform helps educators streamline course delivery while enabling students to study more effectively through active recall, automated quizzes, spaced repetition, and performance analytics.

Aether_learn transforms static learning materials into interactive learning experiences and provides institutions with actionable academic insights to improve student outcomes and retention.

---

# 2. Product Goals

## 2.1 Faculty Efficiency
Reduce quiz creation and grading workload by **70%** through AI-assisted content generation and automated grading workflows.

## 2.2 Student Engagement
Encourage active learning by converting lecture materials into:
- Interactive reading experiences
- Self-testing workflows
- Automated spaced repetition study cycles

## 2.3 Institutional Value
Provide departments and administrators with predictive analytics and early-intervention insights to improve:
- Student retention
- Academic performance
- Accreditation reporting

---

# 3. User Personas

## 3.1 Educator / Professor

### Persona
**Name:** Dr. Evelyn Vance

A professor managing multiple lecture courses who wants to implement continuous low-stakes assessments without spending excessive time creating quizzes or grading responses.

### Core Needs
- Upload and manage course materials
- Generate quizzes automatically
- Review student performance trends
- Identify knowledge gaps quickly
- Override AI grading decisions when necessary

### Database Profile
```json
{
  "user_id": "usr_fac_01jk8z9p",
  "faculty_id": "FAC-CS-992",
  "email": "e.vance@university.edu",
  "department_id": "dept_cs_04",
  "role": "FACULTY",
  "permissions": [
    "course:create",
    "material:upload",
    "quiz:grade",
    "analytics:view_class"
  ],
  "created_at": "2026-01-15T08:30:00Z"
}
```

---

## 3.2 Student

### Persona
**Name:** Liam Chen

A sophomore undergraduate student balancing a demanding STEM workload who struggles with information overload and ineffective passive study methods.

### Core Needs
- Understand large lecture handouts quickly
- Practice using self-generated quizzes
- Track academic progress over time
- Improve retention through active recall

### Database Profile
```json
{
  "user_id": "usr_stu_01jk8z9x",
  "student_id": "SID-883921",
  "matric_number": "MAT-2024-CS-0042",
  "email": "l.chen@student.university.edu",
  "major": "Computer Science",
  "academic_status": "GOOD_STANDING",
  "role": "STUDENT",
  "permissions": [
    "material:read",
    "quiz:take",
    "flashcard:study",
    "analytics:view_self"
  ],
  "created_at": "2026-02-01T10:15:00Z"
}
```

---

## 3.3 System Administrator

### Persona
**Name:** Sarah Jenkins

An institutional IT administrator responsible for account provisioning, access management, data integrity, and compliance.

### Core Needs
- Manage users and enrollments
- Monitor system activity
- Maintain data integrity and compliance
- Enforce role-based access control

### Database Profile
```json
{
  "user_id": "usr_adm_01jk8za0",
  "admin_staff_id": "ADM-IT-044",
  "email": "s.jenkins@it.university.edu",
  "role": "SYSTEM_ADMIN",
  "permissions": ["*"],
  "mfa_configured": true,
  "created_at": "2026-01-01T00:00:00Z"
}
```

---

# 4. Functional Requirements

# 4.1 Faculty Features

## 4.1.1 Smart Document Upload & Processing
Educators can upload:
- PDF
- PPTX
- DOCX

### Requirements
- Maximum upload size: **25MB**
- Maximum document length: **100,000 words**
- Reject files containing active macros
- Automatically:
  - Extract text
  - Clean formatting
  - Chunk content into structured sections
  - Link uploaded material to a `course_id`

---

## 4.1.2 AI Quiz & Question Generator
The system generates **20–30 assessment questions** from uploaded handouts.

### Supported Question Types
- Multiple Choice
- True/False
- Short Answer

### Requirements
- Questions must be categorized by conceptual difficulty
- Professors must review generated questions before publishing
- Educators can:
  - Edit
  - Delete
  - Approve questions

### Database Requirement
Approved questions are stored in the `question_banks` table.

---

## 4.1.3 Hybrid Grading System
### Automatic Grading
The platform automatically grades:
- Multiple Choice
- True/False

### AI-Assisted Short Answer Grading
Short answers are evaluated using semantic similarity against source materials.

The system provides:
- Suggested score
- Justification for grading decision

### Manual Override Requirement
Professors must be able to:
- Override AI-generated scores instantly
- Trigger automatic recalculation of class grade statistics

---

## 4.1.4 Class Blindspot Analytics
The platform analyzes quiz performance to identify weak learning areas.

### Requirements
- Detect topics where student error rates exceed **35%**
- Highlight problematic:
  - Concepts
  - Topics
  - Handout sections
- Help educators adjust lecture focus

---

## 4.1.5 Predictive Early Warning System
The system monitors student engagement and academic performance.

### Tracked Signals
- Reading frequency
- Time spent on materials
- Quiz performance trends

### Alert Logic
Students are flagged when metrics fall **1.5 standard deviations below** class averages.

### Privacy Requirement
Students are flagged anonymously in the faculty dashboard.

---

# 4.2 Student Features

## 4.2.1 Active Recall Reading Experience
Lecture materials are transformed into interactive study content.

### Features
- Toggleable content blocks
- Hidden keywords and vocabulary
- Masked equations and concepts

Students actively retrieve information while reading instead of passively consuming content.

---

## 4.2.2 Automated Spaced Repetition
The system automatically converts important concepts into flashcards.

### Scheduling Algorithm
Aether_learn uses the SM-2 spaced repetition model.

:contentReference[oaicite:0]{index=0}

### Features
- Dynamic review scheduling
- Difficulty-based resurfacing
- Long-term memory optimization

---

## 4.2.3 Self-Directed Mock Quizzes
Students can generate unlimited private quizzes from course materials.

### Requirements
- Practice quizzes do not affect official grades
- Students can repeatedly test understanding independently

---

## 4.2.4 Progress & Mastery Dashboard
Students receive personalized learning analytics.

### Features
- Topic mastery tracking
- Quiz performance history
- Progress trends across courses and modules

### Data Requirement
Progress records are securely linked to the student's immutable `matric_number`.

---

# 4.3 Administrative Features

## 4.3.1 Enrollment & Roster Management
Administrators can batch-import users through CSV uploads.

### Requirements
- Validate unique:
  - `matric_number`
  - `faculty_id`
- Link imported records to existing `user_id` entries
- Prevent duplicate enrollment records

---

## 4.3.2 Audit Logging
The platform maintains immutable logs for:
- Administrative changes
- Role modifications
- Access elevation
- Course structure updates

All logs must be timestamped and traceable.

---

# 5. Non-Functional Requirements

# 5.1 Security, Privacy & Compliance

## FERPA Compliance
The platform must not expose:
- Student PII
- Grade data
- Sensitive academic records

to external public LLM APIs.

AI systems must operate using:
- Anonymized identifiers
- Tokenized contexts
- Secure vector references

---

## Enrollment Integrity
Student-course relationships must use a dedicated `Enrollments` junction table.

### Requirements
- Enforce referential integrity
- Support cascade deletion rules
- Prevent orphaned grading data

---

## Privacy & Consent
### Requirements
- Social or comparative features must be opt-in
- Leaderboards are automatically disabled for classes with fewer than **15 students**

---

## Encryption Standards
### Requirements
- TLS 1.3 for data in transit
- AES-256 encryption for data at rest

---

# 5.2 Performance & Scalability

## Processing Performance
A standard **30-page document** must complete:
- Extraction
- Summarization
- Active recall transformation

within **8 seconds** under normal operating conditions.

---

## Scalability Targets
The system must support:
- **10,000 concurrent student users**
- Database response times below **200ms** during peak examination periods

---

# 5.3 Accessibility

## WCAG Compliance
The platform must fully comply with **WCAG 2.1 Level AA** standards.

### Requirements
- Semantic HTML structure
- Screen reader compatibility
- Keyboard navigation support
- Accessible form labeling

---

# 6. Success Metrics (KPIs)

| KPI | Focus Area | Target |
|---|---|---|
| System Adoption Growth | Verified user growth | 25% month-over-month growth |
| Product Stickiness | DAU / MAU ratio | Greater than 42% |
| Faculty Efficiency | Upload-to-quiz deployment time | Under 3 minutes |
| Student Retention | Mid-semester inactivity/drop-off | Below 5% |
| AI Satisfaction | Positive feedback on AI study tools | 88% satisfaction |

---

# 7. Database Architecture Reference

## Core Relational Structure

```text
+-------------------+             +-------------------------+             +-------------------+
|    USERS TABLE    |             |    ENROLLMENTS TABLE    |             |   COURSES TABLE   |
+-------------------+             +-------------------------+             +-------------------+
| user_id (PK)      |<-----------o| enrollment_id (PK)      |o----------->| course_id (PK)    |
| matric_number     |             | student_id (FK)         |             | course_code       |
| faculty_id        |             | course_id (FK)          |             | department_id     |
+-------------------+             | status                  |             +-------------------+
                                  +-------------------------+
                                              |
                                              v

+-------------------+             +-------------------------+             +-------------------+
| INDIVIDUAL GRADES |             |   QUIZ SYSTEM TRACKER   |             | MATERIALS TABLE   |
+-------------------+             +-------------------------+             +-------------------+
| grade_id (PK)     |             | quiz_id (PK)            |             | material_id (PK)  |
| user_id (FK)      |<-----------o| course_id (FK)          |<-----------o| course_id (FK)    |
| quiz_id (FK)      |             | bank_id (FK)            |             | storage_url       |
| manual_override   |             | risk_delta_score        |             | vector_space_ref  |
+-------------------+             +-------------------------+             +-------------------+
```

---

# 8. MVP Scope Recommendation

## Included in MVP
- Authentication & role management
- Course and enrollment system
- Handout upload & processing
- AI quiz generation
- Auto-grading workflows
- Student analytics dashboard
- Flashcards & spaced repetition
- Mock quizzes
- Faculty performance analytics

## Post-MVP / Future Expansion
- Collaborative study circles
- Peer-to-peer learning features
- Mobile applications
- LMS integrations
- Real-time classroom engagement tools
- Advanced institutional analytics
- AI tutoring assistant
- Voice-based study support

---