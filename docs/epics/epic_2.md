# Epic 2: User Provisioning, Roster Integration & Administrative Pipeline

---

# 1. Epic Overview

## 1.1 Summary
This Epic delivers the administrative provisioning engine and roster ingestion pipeline for Aether_learn. It enables universities to onboard departments, faculty, courses, and students at scale through secure, validated bulk-import workflows.

The Epic focuses on:
- Eliminating administrative friction
- Ensuring strict relational data integrity
- Supporting high-volume institutional onboarding
- Preserving clean enrollment lifecycle management

The system introduces transactional CSV ingestion, enrollment orchestration through the `Enrollments` junction table, and administrative tooling for managing institutional identities and course access.

---

# 2. Objectives

## 2.1 Administrative Efficiency
Enable administrators to provision thousands of users and course enrollments through a single bulk-upload workflow.

## 2.2 Data Integrity
Guarantee relational consistency across:
- Users
- Courses
- Departments
- Enrollments
- Academic records

## 2.3 Enrollment Lifecycle Management
Ensure enrollment changes (e.g., add/drop events) update platform permissions and course access instantly without creating orphaned records.

## 2.4 Secure Institutional Operations
Provide role-restricted administrative tooling with audit logging, transactional validation, and session-level access control.

---

# 3. Target User Personas

## 3.1 System Administrator

### Persona
**Name:** Sarah Jenkins

The primary operational user responsible for institutional onboarding, roster imports, identity management, and enrollment integrity.

### Core Needs
- Bulk-upload roster files
- Detect formatting issues before database writes
- Manage enrollment states safely
- Prevent broken or inconsistent student records
- Monitor audit logs and provisioning outcomes

---

## 3.2 Faculty Member

### Persona
**Name:** Dr. Evelyn Vance

Relies on administrative synchronization to ensure course rosters remain accurate and automatically updated.

### Core Needs
- Automatically receive assigned course sections
- View current enrolled students
- Restrict dropped students from accessing course content

---

## 3.3 Student

### Persona
**Name:** Liam Chen

Depends on automated onboarding to gain immediate access to enrolled courses and academic resources.

### Core Needs
- Access assigned courses immediately
- Maintain immutable academic identity records
- Preserve accurate enrollment history

---

# 4. User Stories

## Administrative Workflows
- As a System Administrator, I want to upload a standardized CSV roster file so that I can bulk-provision users and enrollments in a single action.
- As a System Administrator, I want pre-storage validation checks so that formatting and identity errors are caught before data reaches production.
- As a System Administrator, I want detailed validation feedback so that I can quickly identify and correct problematic records.

---

## Faculty Workflows
- As a Faculty Member, I want my course rosters to sync automatically with institutional enrollment records so that only active students can access course materials and quizzes.

---

## Student Workflows
- As a Student, I want my institutional identity markers (`student_id` and `matric_number`) to remain permanently mapped to my account so that my academic records remain accurate and immutable.

---

# 5. Functional Requirements

# 5.1 Administrative Provisioning Workspace

## 5.1.1 Global Administration Portal
Provide a secure web-based administration interface accessible only to users with `SUPER_ADMIN_LEVEL_1` permissions.

### Supported Operations
Administrators must be able to:
- Create universities
- Create departments
- Create course nodes
- Read institutional records
- Update records
- Delete records where allowed

---

## 5.1.2 Real-Time Account Controls
Administrators must be able to:
- Freeze accounts
- Reactivate accounts

### Requirements
- Actions must apply immediately
- Existing active sessions must be revoked instantly across the platform

---

# 5.2 CSV Ingestion Pipeline

## 5.2.1 File Upload Interface
Provide a secure drag-and-drop upload interface for roster ingestion.

### Requirements
- Supported format: `.csv`
- Maximum file size: **15MB**
- Accessible only from the admin workspace

---

## 5.2.2 Schema Parsing & Mapping Engine
The ingestion engine must:
- Parse incoming CSV structures
- Validate schema consistency
- Map fields into the relational database model

---

## Student Field Mapping (all the fields below are required)
```text
student_id
matric_number 
first_name
last_name
email_primary
major
```

---

## Faculty Field Mapping
```text
faculty_id
first_name
last_name
email_primary
department_id
```

---

# 5.3 Validation & Transactional Integrity

## 5.3.1 Atomic Batch Processing
All bulk-import operations must use strict ACID-compliant transactions.

### Requirements
- If a single row fails validation, the entire import must roll back
- No partial imports are allowed
- Prevent inconsistent or orphaned records

### Example Validation Failures
- Missing `matric_number`
- Invalid email domain
- Unknown `course_id`
- Duplicate institutional identifiers

---

## 5.3.2 Dry-Run Validation Mode
Provide a “Validate Only” mode before committing records to production.

### Requirements
The system must:
- Simulate ingestion without database writes
- Display row-level validation errors
- Highlight field-level violations

### Example Error Output
```text
Row 412: Invalid matric_number format
Row 903: course_id does not exist
Row 1244: Duplicate email address detected
```

---

# 5.4 Enrollment Lifecycle Engine

## 5.4.1 Junction Table Enrollment Management
Student-course relationships must be managed exclusively through the `Enrollments` junction table.

### Requirements
- No static enrollment arrays inside user records
- Every enrollment creates a distinct relational entry
- Enrollment history must remain traceable

---

## 5.4.2 Enrollment States
The system must support the following enrollment lifecycle states:

| State | Description |
|---|---|
| `ACTIVE_ENROLLED` | Student has full course access |
| `DROPPED` | Student access is revoked |
| `AUDIT` | Student has limited non-graded access |

---

## 5.4.3 Cascade Restrictions
Foreign key relationships must enforce `RESTRICT` deletion rules when dependent records exist.

### Protected Dependencies
Deletion must be blocked if linked to:
- Grade ledger entries
- Uploaded course materials
- Quiz records
- Enrollment history

---

# 6. Definition of Done (DoD)

# 6.1 Backend Validation & Integrity

The Epic is considered complete when:

- CSV imports correctly trigger transaction rollbacks during simulated corruption tests
- No student account can exist without:
  - A valid `matric_number`
  - A unique `user_id`
- Changing an enrollment state to `DROPPED` immediately revokes access to:
  - Handouts
  - Quizzes
  - Course assets

---

# 6.2 Frontend Usability & Performance

The admin upload interface must:
- Display upload progress indicators
- Render human-readable validation summaries
- Clearly identify row-level ingestion issues

### Performance Requirement
A roster containing **5,000 records** must process in under **60 seconds** without excessive CPU utilization.

---

# 6.3 Security, Logging & Review

The system must:
- Write immutable timestamped audit logs for every ingestion operation
- Log all administrative provisioning actions
- Pass peer review validation against the core PRD database architecture

---

# 7. Dependencies

## Internal Dependencies
Requires completion of:

### Epic 1: Core Cloud Infrastructure & Database Foundation
The following systems must already exist:
- Relational database schema
- IAM permission middleware
- Authentication services
- Transport security protocols

---

## External Dependencies
Requires:
- University data dictionaries
- Sample roster exports
- Enrollment schema definitions from pilot institutions

These are necessary to ensure real-world CSV compatibility.

---

# 8. Success Metrics (KPIs)

| KPI | Target |
|---|---|
| Department roster onboarding speed | 2,000 students across 15 courses processed in under 2 minutes |
| Data integrity rate | 0% orphaned or disconnected records |
| Validation coverage | 100% malformed rows and invalid entries detected before database writes |

---

# 9. Out of Scope

The following items are explicitly excluded from Epic 2:

## LMS Integrations
No real-time integrations with:
- Canvas LTI 1.3
- Blackboard
- Moodle

These are reserved for Phase 2.

---

## Self-Service Registration
The platform will not support:
- Public sign-up pages
- Student-driven account creation
- Manual student enrollment workflows

All accounts are provisioned administratively.

---

## Course Content Features
This Epic does not include:
- Handout uploads
- AI-generated summaries
- Quiz generation
- Question bank management

These are handled in future Epics.

---

# 10. Technical & Architectural Notes

## Core Architectural Principles
- Transaction-first ingestion design
- Strict relational integrity enforcement
- Immutable academic identity mapping
- Centralized enrollment lifecycle management
- Secure role-based administrative access

---

# 11. Recommended Engineering Considerations

## Suggested Backend Capabilities
- Queue-based ingestion workers for large CSV files
- Background job processing for validation tasks
- Idempotent ingestion operations
- Structured audit log storage
- Database indexing on:
  - `matric_number`
  - `student_id`
  - `faculty_id`
  - `course_id`

---

## Suggested Security Controls
- MFA enforcement for administrators
- IP/session monitoring for privileged accounts
- Signed upload URLs
- Rate limiting on ingestion endpoints
- Immutable audit trail retention

---