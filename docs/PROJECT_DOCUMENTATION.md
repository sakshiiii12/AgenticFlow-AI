# Project Documentation
## Configurable Agentic AI Framework for Intelligent Workflow Automation and Outcome Analysis

**Course:** CDA 403 – Project  
**Programme:** BS in Computer Science and Data Analytics  
**Institution:** Indian Institute of Technology Patna  
**Project duration:** Academic year 2026–2027  
**Initial application domain:** Student admission enquiry and lead management

---

## 1. Introduction

Organisations receive enquiries and service requests through different communication channels. The information may be available in text messages, online forms or conversations. Before an enquiry can be processed, its details often need to be identified, checked, stored and forwarded to the appropriate person.

When these activities are performed manually, the process may become slow and difficult to monitor. Information may be entered more than once, duplicate records may be created, and the status of an enquiry may not be updated consistently.

This project proposes a configurable Agentic AI framework to support the coordination of such workflows. The first use case is student admission enquiry management. The project will be developed incrementally, beginning with a backend foundation and gradually adding data management, AI-assisted processing, decision support and outcome analysis.

## 2. Problem Definition

The project focuses on the gap between receiving an enquiry and completing the subsequent workflow. Enquiry information may be unstructured, while later operations require structured records and verified information. A system is therefore needed to connect information extraction, validation, record management, task allocation and outcome tracking.

The central problem is:

**How can a configurable AI-supported framework coordinate multiple workflow steps, interact with application tools and structured data, and use recorded outcomes to support process improvement while retaining appropriate human oversight?**

## 3. Aim

To design and develop a configurable Agentic AI framework for intelligent workflow automation and outcome analysis, initially demonstrated through a student admission enquiry management use case.

## 4. Objectives

- Understand and document the existing enquiry-management process.
- Design a modular architecture for workflow coordination.
- Accept enquiry information from authorised transcripts, text and forms.
- Extract important fields and convert them into structured records.
- Validate data and check for duplicate enquiries.
- Maintain lead records and workflow status.
- Support counsellor allocation using configurable criteria.
- Include human review for uncertain or important decisions.
- Analyse available outcomes and feedback.
- Evaluate the prototype and document its limitations.

## 5. Scope of the Initial Application

The first version will focus on admission enquiries received by an educational institution.

### 5.1 Input information

The proposed system may accept:
- Text entered through an enquiry form.
- Text conversations.
- Transcripts generated from authorised call recordings.

### 5.2 Information to be identified

Depending on the input, the system may identify:
- Student or enquirer name.
- Contact number.
- Interested course or programme.
- Other relevant enquiry details, where available.

### 5.3 Expected workflow

1. Receive an enquiry.
2. Extract relevant information.
3. Validate required fields and course details.
4. Search for a possible existing enquiry.
5. Create a new lead or update an existing record.
6. Generate or retain a unique lead identifier.
7. Identify a suitable counsellor based on configured criteria.
8. Track follow-up and enrolment status.
9. Analyse outcomes and feedback.

These are proposed functions. Their implementation will be recorded as separate milestones.

## 6. Understanding the Agentic Approach

A conventional application generally performs operations according to predefined requests and fixed program logic. An agentic approach aims to coordinate a task through multiple steps, use tools when required and select a next action based on the available information and current state.

In this project, the agentic layer is planned to coordinate specialised tasks. For example, after receiving an enquiry, it may request information extraction, call a validation service, check existing records and then recommend the next workflow action.

The framework is not intended to allow an AI model to make every decision without control. Important operations, uncertain information and decisions affecting people should include validation rules and human review. The exact agent architecture and orchestration approach will be selected after reviewing technical feasibility.

## 7. Proposed High-Level Architecture

The planned architecture consists of the following logical components:

| Component | Responsibility |
|---|---|
| Input layer | Receives text, forms or authorised transcripts |
| Processing layer | Cleans and prepares input for further processing |
| Extraction component | Identifies relevant enquiry fields |
| Validation component | Checks completeness and verifies available reference data |
| Lead management service | Creates, updates and retrieves lead records |
| Agent orchestration layer | Coordinates tasks and determines the next action |
| Tool / database interface | Provides controlled access to APIs and stored records |
| Human review interface | Allows authorised staff to review or correct outputs |
| Outcome analysis component | Summarises workflow status and recorded outcomes |

### 7.1 Conceptual data flow

`Input → Pre-processing → Extraction → Validation → Duplicate Check → Lead Management → Allocation Support → Follow-up → Outcome Analysis`

This is a conceptual design and may be revised during implementation.

## 8. Methodology and Development Plan

The project will follow an incremental development methodology. Each stage will be designed, implemented and tested before the next major stage is added.

| Phase | Planned work | Expected evidence |
|---|---|---|
| 1. Foundation | Repository, environment and basic backend API | Working FastAPI application |
| 2. Data design | Define entities and database relationships | Database schema and models |
| 3. Lead APIs | Create, retrieve and update enquiry records | Tested API endpoints |
| 4. Input processing | Prepare text/transcript input and extract fields | Extraction examples and tests |
| 5. Validation | Validate fields, course information and duplicates | Validation and duplicate-check tests |
| 6. Agent coordination | Coordinate services and tool calls | Demonstrable multi-step workflow |
| 7. Allocation and review | Support counsellor assignment and human verification | Allocation examples and review flow |
| 8. Outcome analysis | Summarise statuses and feedback | Analysis outputs |
| 9. Evaluation | Test functionality, reliability and limitations | Test results and final report |

The sequence is provisional and may be adjusted based on implementation findings and supervisor feedback.

## 9. Technology and Tools

| Technology | Intended use | Current status |
|---|---|---|
| Python | Main programming language | Selected |
| FastAPI | Backend API development | Basic application implemented |
| Pydantic | Request and data validation | Dependency included |
| PostgreSQL | Relational data storage | Planned |
| SQLAlchemy | Database interaction / ORM | Dependency included; integration pending |
| Alembic | Database schema migrations | Dependency included; integration pending |
| AI / NLP tools | Information extraction and agentic processing | To be evaluated |
| Pytest and HTTPX | Automated API testing | Dependencies included; test suite to be developed |
| Git and GitHub | Version control and documentation | In use |

## 10. Work Completed So Far

As of 23 December 2026:

1. A dedicated GitHub repository named `AgenticFlow-AI` has been created.
2. The initial Python backend structure has been prepared.
3. The required project dependencies have been listed in `requirements.txt`.
4. A basic FastAPI application has been implemented in `app/main.py`.
5. A root endpoint (`/`) and a health-check endpoint (`/health`) have been added.
6. The backend was executed locally and the available endpoints were tested successfully.

### 10.1 Current implementation boundary

The completed work represents the initial backend foundation only. Database integration, lead-management APIs, AI-based extraction, agent orchestration, counsellor allocation and outcome analysis remain future implementation tasks unless separately demonstrated and documented.

## 11. Planned Evaluation

The prototype will be evaluated progressively using test cases appropriate to each implemented module. Possible evaluation areas include:

- Whether API endpoints return the expected responses.
- Whether required enquiry fields are extracted correctly.
- Whether invalid or incomplete records are identified.
- Whether duplicate enquiries are handled consistently.
- Whether workflow actions are recorded correctly.
- Whether allocation recommendations follow the configured criteria.
- Whether outcome summaries accurately reflect the stored records.

Quantitative metrics will be selected when the relevant modules and test datasets are available. Results will be reported only after actual testing.

## 12. Ethical, Privacy and Security Considerations

The project may involve names, contact numbers and conversation transcripts. Such information must be handled responsibly.

- Use call recordings only when the required permission and consent have been obtained.
- Prefer synthetic or anonymised records for development and demonstrations.
- Do not upload personal data, call recordings, API keys, passwords or private configuration files to the public GitHub repository.
- Restrict access to records and operations where required.
- Provide human review for uncertain AI outputs and important decisions.
- Document limitations and possible errors in extraction or recommendations.

## 13. Current Limitations

At the current stage, the project contains only the basic backend foundation. The complete proposed workflow has not yet been implemented. The database schema, AI components, agent coordination strategy and evaluation measures will be finalised during subsequent development stages.

The framework's eventual performance will depend on input quality, the availability of reliable institutional data and the suitability of the selected AI methods.

## 14. Future Enhancements

After the admission enquiry use case is implemented and evaluated, the framework may be adapted for other workflows such as healthcare appointment enquiries, e-commerce customer support and business service requests. This would require suitable domain-specific data, rules and configurations.

Additional enhancements may include improved monitoring, configurable workflow definitions, richer analytics and integration with authorised communication channels.

## 15. References and Technical Resources

The following official documentation will be used during development:

- Python documentation: https://docs.python.org/3/
- FastAPI documentation: https://fastapi.tiangolo.com/
- Pydantic documentation: https://docs.pydantic.dev/
- SQLAlchemy documentation: https://docs.sqlalchemy.org/
- PostgreSQL documentation: https://www.postgresql.org/docs/
- GitHub documentation: https://docs.github.com/

Further research papers and technical references relevant to agentic systems, information extraction and workflow automation will be added as the literature review progresses.

---

**Repository:** https://github.com/sakshiiii12/AgenticFlow-AI

*This document describes the current academic project plan and implementation status. It will be revised as design decisions, implementation and evaluation progress.*
