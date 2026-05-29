# Epic 7: Automated Spaced Repetition Flashcard System

---

# 1. Epic Overview

## 1.1 Summary
Epic 7 delivers the automated retention and memory reinforcement engine of the Aether_learn platform. The system transforms passive reading into active recall by automatically extracting important concepts, definitions, and formulas from uploaded course materials and converting them into personalized flashcard decks.

The Epic is powered by a modified implementation of the **SuperMemo SM-2 spaced repetition algorithm**, allowing flashcards to resurface at dynamically calculated intervals based on each student's recall performance.

The objective is to:
- Improve long-term retention
- Reduce inefficient cramming
- Personalize study schedules automatically
- Encourage consistent daily learning habits

---

# 2. Goals & Objectives

## 2.1 Automated Study Preparation
Eliminate the manual overhead of creating study flashcards by automatically generating review material from course handouts.

## 2.2 Personalized Memory Reinforcement
Adapt flashcard review schedules dynamically based on individual recall performance and retention difficulty.

## 2.3 Consistent Daily Learning
Encourage continuous study behavior through daily review queues, streak tracking, and mobile-friendly study experiences.

## 2.4 Scalable Retention Infrastructure
Ensure the scheduling engine can efficiently process millions of flashcard review state updates without degrading application performance.

---

# 3. Target User Personas

## 3.1 Student

### Persona
**Liam Chen**

Primary user of the flashcard system. Uses automated flashcard generation and personalized review scheduling to optimize study time across demanding university coursework.

### Core Needs
- Automatically generated study materials
- Personalized review timing
- Daily study organization
- Mobile-friendly review experience

---

## 3.2 Faculty / Educator

### Persona
**Dr. Evelyn Vance**

Secondary collaborator who monitors overall class study participation and improves flashcard quality for difficult concepts.

### Core Needs
- Review auto-generated flashcard quality
- Add or refine important definitions
- Monitor class-wide review participation trends

---

## 3.3 System Administrator

### Persona
**Sarah Jenkins**

Responsible for maintaining flashcard scheduling performance and database scalability.

### Core Needs
- Efficient processing of millions of scheduling updates
- Stable background queue performance
- Database optimization and integrity

---

# 4. User Stories

- **As a Student,** I want key concepts and formulas automatically converted into flashcards so that I can begin studying immediately without manually creating cards.

- **As a Student,** I want flashcards to reappear based on how well I remember them so that I focus more on weak areas instead of repeatedly reviewing concepts I already know.

- **As a Student,** I want to track daily review counts and study streaks from my mobile browser so that I can maintain consistent study habits.

- **As a Faculty Member,** I want visibility into class-wide flashcard participation metrics so that I can evaluate overall student engagement before examinations.

---

# 5. Functional Requirements

# 5.1 Automated Flashcard Extraction & Deck Generation

## 5.1.1 Contextual Concept Extraction
The system must automatically extract important learning content from ingested course materials.

### Requirements
- Process structured text chunks from uploaded handouts
- Detect:
  - Definitions
  - Key concepts
  - Formulas
  - Important terminology
- Automatically generate:
  - Flashcard fronts
  - Flashcard backs
- Link generated cards to the parent `material_id`

---

## 5.1.2 Manual Flashcard Creation
Students must be able to create private custom flashcards.

### Requirements
- Support text-based custom flashcards
- Allow cards to be grouped by course deck
- Store custom cards independently from institution-generated materials

---

# 5.2 SM-2 Spaced Repetition Scheduling Engine

## 5.2.1 Recall Quality Scoring
During flashcard review sessions, students must rate how well they remembered each card.

### Scoring Scale

| Score | Meaning |
|---|---|
| 5 | Perfect recall |
| 4 | Correct recall with slight hesitation |
| 3 | Correct recall with significant effort |
| 2 | Incorrect recall, but answer felt familiar |
| 1 | Incorrect recall with weak familiarity |
| 0 | Complete blackout / no recall |

---

## 5.2.2 Interval Optimization Engine
The scheduling system must dynamically calculate future review intervals using a modified SM-2 algorithm.

### Review Interval Logic

:contentReference[oaicite:0]{index=0}

### Reset Logic

:contentReference[oaicite:1]{index=1}

### Ease Factor Update Formula

:contentReference[oaicite:2]{index=2}

### Requirements
- Recalculate intervals after every review interaction
- Dynamically adjust card difficulty
- Prioritize weak memory areas
- Reset poorly recalled cards into immediate review cycles

---

## 5.2.3 Flashcard State Persistence
Every review interaction must immediately update the flashcard scheduling database.

### Required State Updates
- `ease_factor`
- `repetitions_count`
- `next_review_due_timestamp`
- Review history linked to `user_id`

---

# 5.3 Flashcard Review Experience

## 5.3.1 Mobile-Responsive Review Interface
The flashcard review UI must support both mobile and desktop experiences.

### Requirements
- Touch-friendly layout
- Swipe-based interaction support
- Click-to-flip animations
- Large tap targets
- Responsive scaling across devices

---

## 5.3.2 Keyboard Accessibility
The interface must support efficient keyboard-based reviewing.

### Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| `Space` | Flip flashcard |
| `0-5` | Submit recall quality score |

---

## 5.3.3 Daily Review Dashboard
Students must receive a clear overview of their study workload.

### Dashboard Sections
- Due Today for Review
- New Cards Discovered
- Daily streak metrics
- Review completion progress

---

# 6. Definition of Done (DoD)

Epic 7 is considered complete when algorithmic accuracy, usability, accessibility, performance, and privacy requirements are validated.

---

# 6.1 Algorithmic Validation

### Requirements
- Unit tests verify accurate SM-2 scheduling calculations across scores 0–5
- Ease factor calculations update correctly
- Review intervals recalculate accurately
- Cards reset correctly when quality scores fall below 3

---

# 6.2 Interface & Accessibility

### Requirements
- Review interface scales correctly across:
  - Desktop
  - Tablet
  - Mobile browsers
- Swipe gestures and keyboard shortcuts function reliably
- Flashcard content is screen-reader compatible
- UI complies with **WCAG 2.1 Level AA**

---

# 6.3 Performance & Scalability

### Requirements
- Flashcard review submissions process in **under 150 milliseconds**
- Scheduling recalculations save to the database in **under 150 milliseconds**
- Background queue workers efficiently generate daily review queues at large scale
- Infrastructure supports millions of active flashcard relationships

---

# 6.4 Privacy & Data Isolation

### Requirements
- Flashcard scheduling records remain isolated to individual `user_id` values
- Students cannot access or modify other users' flashcard data
- Scheduling history remains securely protected

---

# 7. Dependencies

## Internal Dependencies

Epic 7 depends on the following platform systems:

| Dependency | Purpose |
|---|---|
| Epic 1: Core Infrastructure | User management and relational database mappings |
| Epic 3: Ingestion Engine | Structured text chunking and concept extraction |

---

# 8. Success Metrics (KPIs)

| KPI | Target |
|---|---|
| Daily Review Completion Rate | Greater than 90% among active users |
| Scheduling Processing Speed | Under 150 milliseconds per review interaction |
| Algorithm Satisfaction Score | Greater than 85% positive user feedback on review timing accuracy |

---

# 9. Out of Scope

The following features are excluded from Epic 7 implementation:

## Not Included in This Phase
- Public flashcard sharing marketplaces
- Community deck voting systems
- Multimedia flashcards (audio, video, handwriting, sketches)
- Text-to-speech flashcard narration
- Voice-assisted review sessions

All flashcards in this phase are limited to text and markdown-based content only.

---