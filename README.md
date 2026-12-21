# CodeCompass AI

**AI-Powered GitHub Repository Analyzer & Codebase Understanding Assistant**

Understand Any Codebase. Navigate Smarter. Develop Faster.

---

## 1. Project Overview

CodeCompass AI is an intelligent developer assistant designed to simplify the process of understanding unfamiliar GitHub repositories.

It analyzes repository structures, extracts project metadata, explores source files and aims to provide AI-powered explanations and contextual insights.

The goal is to make codebase exploration easier, faster and more accessible for developers, especially beginners.

## 2. Problem Statement

Understanding an unfamiliar software repository can be challenging. Developers often spend significant time exploring folders, reading source files and identifying how different components work together.

CodeCompass AI aims to simplify this process through automated repository analysis and AI-assisted code understanding.

## 3. Project Objectives

- Automate GitHub repository information extraction.
- Analyze repository folders and file organization.
- Identify file types and extensions.
- Retrieve and inspect source code files.
- Explain complex code in simple language.
- Enable context-aware repository question answering.
- Improve developer onboarding.

## 4. Key Features

### Implemented Features

- [x] GitHub URL Validation
- [x] Repository Metadata Extraction
- [x] Repository File Listing
- [x] Source File Retrieval
- [x] Folder Structure Analysis
- [x] File Type Analysis
- [x] Repository summary generation
- [x] Total file and folder count
- [x] File type distribution
- [x] Display repository name, description, stars, and programming languages.
- [x] Shows total files, total folders, and file type distribution.
- [x] - Automated repository structure analysis.

### Planned Features

- [ ] AI-Powered Code Explanation
- [ ] Semantic Code Search
- [ ] RAG-Based Question Answering
- [ ] Repository Architecture Analysis
- [ ] Beginner-Friendly Contribution Suggestions
- [ ] Interactive Web Interface

## 5. System Architecture

```text
             USER
               |
               v
      GitHub Repository URL
               |
               v
       URL Validation
               |
               v
       GitHub REST API
               |
               v
    Repository Information
               |
               v
       File Extraction
               |
               v
     Structure Analysis
               |
               v
       Source Code Data
               |
               v
       RAG Pipeline
               |
               v
       AI Processing
               |
               v
    Contextual Explanations
               |
               v
       USER INTERFACE
```

*Note: AI and RAG components represent planned development.*

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Git & GitHub | Version control |
| GitHub REST API | Repository data extraction |
| FastAPI | Backend development |
| Streamlit | User interface |
| RAG | Context-aware code understanding |
| ChromaDB | Vector database |
| Docker | Containerization |
| GitHub Actions | CI/CD automation |
| Unittest | Unit testing |

*Some technologies are planned for future integration.*

## 7. Project Structure

```text
CodeCompass-AI/
|
|-- src/
|   |-- __init__.py
|   |-- main.py
|   |-- github_validator.py
|   |-- repo_info.py
|   |-- repo_files.py
|   |-- file_reader.py
|   |-- folder_analyzer.py
|
|-- tests/
|   |-- test_github_validator.py
|   |-- test_repo_info.py
|   |-- test_repo_files.py
|   |-- test_file_reader.py
|   |-- test_folder_analyzer.py
|
|-- docs/
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## 8. Installation and Setup

## Requirements

- Python 3.10 or higher
- pip
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Srushti0300/CodeCompass-AI.git
```

### Step 2: Navigate to the Project

```bash
cd CodeCompass-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows:

```powershell
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## 9. Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests
```

The project uses Python's built-in `unittest` framework to validate individual modules.

## Test Coverage

The test suite covers:
- GitHub Repository URL validation
- Repository information retrieval
- Repository file listing
- File content reading
- Folder structure analysis
- Repository summary generation

## 10. Development Roadmap

| Phase | Development | Status |
|---|---|---|
| 1 | Project Initialization | Completed |
| 2 | GitHub URL Validation | Completed |
| 3 | Repository Metadata Extraction | Completed |
| 4 | Repository File Exploration | Completed |
| 5 | Folder Structure Analysis | Completed |
| 6 | Code Explanation Engine | Upcoming |
| 7 | RAG Pipeline Integration | Upcoming |
| 8 | Backend API Development | Upcoming |
| 9 | Frontend Development | Upcoming |
| 10 | Testing and Deployment | Upcoming |

## 11. Future Scope

- AI-powered code summarization.
- Semantic search across repository files.
- Dependency and architecture analysis.
- Automated repository documentation.
- Context-aware developer assistance.
- Cloud deployment and scalability.

## 12. Author

**Srushti Jamdar**

AI & Machine Learning Engineering Student

GitHub: https://github.com/Srushti0300

---

## 13. Project Documentation

For architecture and workflow details, see:

- [Project Architecture](docs/architecture.md)

## Project Status
CodeCompass AI is actively under devlopment. New features, improvements, and tests are being added regularly.

**CodeCompass AI — Making Codebases Easier to Understand.**