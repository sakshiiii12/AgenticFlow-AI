# AgenticFlow-AI
### Configurable Agentic AI Framework for Intelligent Workflow Automation and Outcome Analysis

**Project:** Individual, year-long academic project  
**Institution:** Indian Institute of Technology Patna  
**Programme:** BS in Computer Science and Data Analytics  
**Course:** CDA 403 – Project  
**Initial application domain:** Student admission enquiry and lead management

## 1. Overview
AgenticFlow-AI is a proposed configurable framework for coordinating multi-step workflows using AI-based components (agents), software tools and structured data. The first use case is student admission enquiry management.

Admission enquiries may arrive through phone calls, text conversations or online forms. Staff may need to identify a student's requirements, verify course information, avoid duplicate records, assign a counsellor and track the enquiry outcome. The proposed framework aims to connect these activities in a structured workflow, with validation and human review where appropriate.

> **Current status:** The initial FastAPI backend foundation has been created and tested. The complete agentic workflow described here is the planned project scope; it is not yet implemented.

## 2. Problem Statement
Enquiry information is often received in unstructured formats and must be manually transferred into a system before further action can be taken. This can lead to repeated data entry, duplicate records, delayed allocation and limited visibility of outcomes.

The project explores a configurable framework that combines information extraction, validation, tool interaction, decision support and outcome analysis in one workflow.

## 3. Aim and Objectives
The aim is to design and develop a configurable Agentic AI framework for intelligent workflow automation and outcome analysis.

Objectives:
1. Model a real-world enquiry-management workflow.
2. Design a modular backend for structured and unstructured enquiry information.
3. Extract details such as name, contact number and course interest.
4. Validate information against institution-defined records.
5. Identify duplicate enquiries and maintain lead records.
6. Support counsellor allocation using requirements and availability.
7. Track workflow status and interaction outcomes.
8. Analyse outcomes and feedback to identify possible improvements.
9. Keep the design configurable for future domain adaptation.

## 4. Initial Use Case and Proposed Workflow
The first implementation focuses on student admission enquiries.

1. **Enquiry input:** Receive an authorised call transcript, text conversation or structured form.
2. **Information extraction:** Identify name, contact number and interested course.
3. **Validation:** Check required fields and course information.
4. **Duplicate check:** Search for a possible existing enquiry.
5. **Lead management:** Create or update a lead record with a unique identifier.
6. **Allocation support:** Identify a suitable counsellor using configured criteria.
7. **Follow-up tracking:** Record lead status and interaction outcomes.
8. **Outcome analysis:** Summarise available records and feedback.

These are intended capabilities and will be implemented and evaluated incrementally.

## 5. Proposed System Design
| Module | Planned responsibility |
|---|---|
| Input interface | Accept enquiry data from supported sources |
| Information extraction | Convert unstructured input into structured fields |
| Validation and duplicate check | Check required fields, course data and existing records |
| Lead management | Create, update and track lead records |
| Agent / decision layer | Coordinate tasks and select the next workflow action |
| Tool and database layer | Interact with application services and stored data |
| Human review | Verify or correct important outputs |
| Outcome analysis | Summarise statuses, feedback and workflow results |

**Conceptual workflow:**  
`Enquiry Input → Extraction → Validation → Duplicate Check → Lead Record → Allocation Support → Follow-up → Outcome Analysis`

The planned agentic aspect is the coordination of multiple steps, use of tools and selection of subsequent actions based on workflow state. The system is intended to go beyond a fixed form-submission or CRUD application.

## 6. Technology Stack
| Area | Technology / approach | Status |
|---|---|---|
| Programming language | Python | Selected |
| Backend API | FastAPI | Initial backend created |
| Data validation | Pydantic | Dependency included |
| Database | PostgreSQL with SQLAlchemy | Planned |
| Database migrations | Alembic | Dependency included; integration pending |
| AI / language processing | To be evaluated | Planned |
| Testing | Pytest and HTTPX | Dependencies included; tests to be developed |
| Version control | Git and GitHub | In use |

## 7. Repository Structure
```text
AgenticFlow-AI/
├── app/
│   ├── __init__.py
│   └── main.py
├── docs/
│   └── PROJECT_DOCUMENTATION.md
├── reports/
│   └── README.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

The structure will expand as modules, tests, database models and reports are added.

## 8. Current Progress
As of **23 December 2026**, the following initial work has been completed:
- Created a dedicated GitHub repository for source code and documentation.
- Prepared the initial Python project structure and dependency list.
- Created a basic FastAPI application in `app/main.py`.
- Added a root endpoint (`/`) and a health-check endpoint (`/health`).
- Ran the backend locally and successfully tested the available endpoints.

### Planned next steps
- Design the database schema for enquiries, leads, courses, counsellors and workflow status.
- Integrate PostgreSQL and SQLAlchemy.
- Develop enquiry and lead-management API endpoints.
- Add validation and duplicate-detection logic.
- Evaluate information-extraction and agent-orchestration approaches.
- Implement allocation support, human review and outcome analysis.
- Add automated tests and document evaluation results.

## 9. Run the Current Backend
These instructions apply to the current basic FastAPI backend.

1. Clone the repository:
   ```bash
   git clone https://github.com/sakshiiii12/AgenticFlow-AI.git
   cd AgenticFlow-AI
   ```
2. Create and activate a virtual environment (Windows):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Open:
   - API root: http://127.0.0.1:8000/
   - Health check: http://127.0.0.1:8000/health
   - Interactive API documentation: http://127.0.0.1:8000/docs

## 10. Expected Outcomes
The intended final prototype will demonstrate how configurable AI-supported agents and software tools can coordinate an enquiry workflow. Expected capabilities include structured lead information, validation, duplicate checking, allocation support, status tracking and outcome summaries, subject to successful implementation and evaluation.

## 11. Scope, Limitations and Responsible Use
The initial prototype is limited to student admission enquiries. AI-generated extraction or recommendations may contain errors; validation and human review are therefore important. Call recordings and personal contact information will only be used with appropriate authorisation and consent. Use synthetic or anonymised development data, and never commit sensitive information or credentials to this public repository.

## 12. Future Scope
After implementation and evaluation of the initial use case, the framework may be adapted to healthcare appointment enquiries, e-commerce customer support and business service workflows. Such extensions will require domain-specific configuration and validation.

## 13. Academic Documentation
Detailed design, methodology, progress updates and reports will be maintained in the `docs/` and `reports/` directories. Features described as planned or proposed should not be considered complete until implementation and testing are documented.

**Project repository:** https://github.com/sakshiiii12/AgenticFlow-AI
