# Epic 3: Smart Document Ingestion & AI Processing Engine

---

# 1. Epic Overview

## 1.1 Summary
This Epic delivers the core document ingestion and AI processing pipeline for Aether_learn. It transforms static academic materials into structured, searchable, and AI-ready learning content that powers downstream platform features such as:
- Active Recall
- Flashcards
- Quiz Generation
- Semantic Search
- Student Study Dashboards

The pipeline is designed for a high-volume academic environment and prioritizes:
- Performance
- Security
- Cost efficiency
- Data privacy
- Scalability

The system validates, sanitizes, parses, chunks, anonymizes, and vectorizes uploaded academic materials while enforcing strict operational guardrails to protect infrastructure stability and prevent uncontrolled AI processing costs.

---

# 2. Goals & Objectives

## 2.1 Faculty Experience
Provide educators with a fast and reliable upload workflow for existing academic materials without requiring manual reformatting.

## 2.2 Student Learning Enablement
Convert dense lecture content into logically segmented semantic structures that improve navigation, comprehension, and downstream AI learning experiences.

## 2.3 Infrastructure Protection
Prevent malicious uploads, oversized files, and runaway AI token usage through strict validation and sanitization rules.

## 2.4 Data Privacy & Compliance
Ensure no sensitive university or student metadata is exposed to external AI embedding services during processing.

---

# 3. User Personas

## 3.1 Faculty / Educator

### Persona
**Dr. Evelyn Vance**

The primary content provider for the ingestion pipeline.

### Needs
- Drag-and-drop upload experience
- Support for existing lecture materials
- Reliable parsing without confusing errors
- Preservation of document structure and formatting

### Supported Content
- Lecture slides
- Course handouts
- Syllabi
- Structured academic notes

---

## 3.2 Student

### Persona
**Liam Chen**

The downstream beneficiary of processed content.

### Needs
- Clear semantic organization of study materials
- Searchable and logically chunked content
- Accurate preservation of educational context
- High-quality outputs for quizzes and flashcards

---

## 3.3 System Administrator

### Persona
**Sarah Jenkins**

Responsible for infrastructure stability and operational governance.

### Needs
- Strict upload constraints
- Protection against malicious files
- Controlled AI processing costs
- Stable worker performance under scale

---

# 4. User Stories

## Faculty Stories
- As a Faculty Member, I want to upload `.pdf`, `.pptx`, and `.docx` files so that they can be converted into interactive study content.
- As a Faculty Member, I want formatting, lists, and embedded educational structures preserved so that generated learning materials remain accurate and useful.
- As a Faculty Member, I want clear upload feedback so that I understand the current processing stage of my document.

---

## Student Stories
- As a Student, I want processed materials to be broken into logical concept sections so that complex subjects are easier to study and navigate.

---

## Administrator Stories
- As a System Administrator, I want oversized or unsafe files rejected immediately so that processing workers remain stable and cloud AI costs stay controlled.

---

# 5. Functional Requirements

# 5.1 Faculty File Ingestion Interface

## 5.1.1 Upload Portal
Provide a drag-and-drop upload interface within the Faculty Dashboard.

### Supported File Formats
- PDF (`.pdf`)
- PowerPoint (`.pptx`)
- Word Documents (`.docx`)

### Requirements
- Support single and multi-file uploads
- Display upload progress in real time
- Provide clear validation error messaging

---

## 5.1.2 Real-Time Processing Tracker
The UI must display ingestion progress through distinct pipeline stages.

### Processing States
1. Uploading
2. Security Scanning
3. Text Extraction
4. Semantic Chunking
5. AI Processing
6. Interactive Study Guide Generation

---

# 5.2 Ingestion Guardrails & Validation

## 5.2.1 File Size Limits
### Requirements
- Maximum file size: **25MB**
- Reject oversized uploads immediately at the application layer
- Display clear user-facing error messages

---

## 5.2.2 Word Count & Token Protection
The system must execute a lightweight pre-parse validation pass before AI processing.

### Requirements
- Maximum document size: **100,000 words**
- Abort processing for oversized documents
- Prevent excessive AI token usage and infrastructure overload

---

## 5.2.3 Malware & Script Sanitization
All uploaded files must pass a security validation sweep.

### The System Must Detect and Reject
- Executable macros
- Embedded scripts
- Hidden iframe payloads
- Suspicious binary content

### Security Requirement
Unsafe files must be:
- Rejected
- Quarantined
- Logged for audit review

---

# 5.3 Structural Parsing & Content Processing

## 5.3.1 Multi-Format Parsing Engine
Backend workers must extract readable text from:
- Multi-column PDFs
- PowerPoint tables
- Structured academic documents
- Stylized lists and formatted content

### Requirements
- Preserve reading order
- Maintain semantic structure
- Handle complex academic formatting reliably

---

## 5.3.2 Semantic Chunking Engine
The pipeline must divide extracted text into structured semantic chunks suitable for AI processing and retrieval.

### Chunking Rules
- Target chunk size: **500–800 tokens**
- Preserve:
  - Headings
  - Subheadings
  - Paragraph boundaries
  - Topic continuity

### Requirements
- Avoid splitting concepts mid-section
- Avoid truncating sentences or keywords
- Preserve educational context

---

# 5.4 Anonymization & Vector Indexing

## 5.4.1 Data Anonymization Layer
Before external AI embedding generation occurs, all content must pass through an anonymization gateway.

### Requirements
Remove or tokenize:
- Student identifiers
- Institutional metadata
- Internal routing references
- Sensitive academic identifiers

### Privacy Goal
Prevent leakage of identifiable academic information to external AI providers.

---

## 5.4.2 Vector Embedding & Storage
The system converts semantic chunks into vector embeddings using a standardized embedding model.

### Requirements
- Store embeddings securely in a production vector database
- Link embeddings to:
  - `material_id`
  - `course_id`
- Preserve immutable parent-child relationships between source materials and vector chunks

---

# 6. Definition of Done (DoD)

# 6.1 Parsing & Extraction Quality

### Requirements
- Multi-column PDF extraction accuracy exceeds **98%**
- Chunking logic preserves semantic continuity
- No sentence truncation or concept fragmentation occurs during segmentation

---

# 6.2 Security & Validation

### Requirements
- Files over:
  - 25MB
  - 100,000 words

must be blocked before processing begins.

- Malicious files containing macros or scripts must be detected and rejected successfully.
- Security audits must verify that no student PII is transmitted to external embedding services.

---

# 6.3 Performance Targets

### Requirements
The full ingestion lifecycle for a standard 30-page document must complete within:

**Under 8 seconds**

### Included Stages
- Upload validation
- Parsing
- Chunking
- Vector embedding
- Index storage

---

# 6.4 Logging & Error Handling

### Requirements
All ingestion failures and warnings must include:
- Unique error identifiers
- Timestamped logs
- Structured operational metadata

### Logged Events
- Upload failures
- Parsing failures
- Security rejections
- Validation errors
- AI processing failures

---

# 7. Dependencies

# 7.1 Internal Dependencies

This Epic depends on completion of:

## Epic 1: Core Cloud Infrastructure & Security Architecture

### Required Components
- Network routing
- VPC configuration
- IAM role validation
- Parent relational database tables:
  - `Courses`
  - `Materials`

---

# 7.2 External Dependencies

### Requirements
- Access to vector embedding APIs
- Operational cloud AI infrastructure
- Configured vector database services

---

# 8. Success Metrics (KPIs)

| KPI | Target |
|---|---|
| Processing Latency | 95th percentile under 8 seconds |
| Ingestion Success Rate | Greater than 99% for valid documents |
| AI Cost Protection | 0% runaway token incidents |
| Parsing Accuracy | Greater than 98% extraction fidelity |
| Security Detection Accuracy | 100% detection of known malicious test payloads |

---

# 9. Technical Constraints & Architecture Notes

## Security Constraints
- All uploads must pass through validation before parsing
- No direct AI processing on raw uploaded content
- External AI requests must use anonymized payloads only

---

## Scalability Constraints
The ingestion architecture must support:
- Parallel processing workers
- Queue-based asynchronous execution
- High-volume faculty uploads during peak academic periods

---

## Storage Constraints
The system must maintain immutable relationships between:
- Source documents
- Semantic chunks
- Embedding vectors
- Course records

---

# 10. Out of Scope

The following features are explicitly excluded from Epic 3:

## Student Active Recall UI
Frontend masking layers and interactive reading experiences are handled in **Epic 6**.

---

## Flashcard Scheduling System
SM-2 scheduling logic and review workflows are handled in **Epic 7**.

---

## Quiz Review & Publishing Interface
Faculty quiz staging and publishing workflows are handled in **Epic 4**.

---

## OCR for Scanned Documents
This Epic does not support:
- Scanned image parsing
- Handwritten note recognition
- Low-resolution image OCR

### Assumption
All uploaded files contain native digital text layers.

---