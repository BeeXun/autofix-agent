# AutoFix Agent

AI-powered GitHub Issue Auto Repair System

Automatically analyze GitHub issues,
generate bug fix suggestions,
and prepare code patches using LLM Agents.

---

## Features

- GitHub Issue Webhook Trigger
- AI Issue Analysis
- Root Cause Detection
- Suggested Fix Generation
- Example Code Patch Output
- Docker Deployment Ready

---
## Tech Stack

- Python
- FastAPI
- OpenAI API
- GitHub Webhook
- Docker

---

## Quick Start

### 1. Clone Project

```bash
git clone https://github.com/beexun/autofix-agent.git
cd autofix-agent

2. Install
pip install -r requirements.txt

3. Configure ENV
cp .env.example .env

4. Run
uvicorn app.main:app --reload

Future Roadmap
Auto Patch Generator
Auto Pull Request Creator
Multi-Agent Collaboration
GitHub Actions Deployment
Redis + Celery Async Queue

