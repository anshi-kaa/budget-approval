# Budget Approval Register

A self-initiated project that replaces a pen-and-paper cost and budget approval register with a sequential, role-based digital workflow.

## Problem
During my internship at a sugar and distillery unit, I saw that cost and budget approvals were still done on pen and paper. Each entry was written in a physical register and signed one after another by three people. This made records hard to keep, hard to search, and hard to trust, and there was no easy way to see where an entry was stuck or who had approved it.

I wanted to digitize this process, so I built the whole workflow as a web app.

## Solution
The app moves each entry through the same three signatures as the paper register, but enforces the order in software:

**Initiator → Authority 1 → Authority 2**

- Authority 1 can't see or act on an entry until the Initiator submits it
- Authority 2 can't see or act on it until Authority 1 approves it
- No one can skip a step or edit someone else's decision
- If an entry is rejected at either stage, it goes back to the Initiator to fix and resubmit

**Status flow:** `DRAFT → PENDING_AUTH1 → PENDING_AUTH2 → COMPLETED` (or `REJECTED`)

▶️ **[Watch the demo (Loom)](https://drive.google.com/file/d/1mFeEYEezHGtHPxLgGemLztfU7BaNt8I8/view?usp=share_link)**

## How It Works
1. The **Initiator** creates an entry (PR number, date, cost, budget, remarks) and signs and submits it.
2. **Authority 1** sees it in their pending list and approves or rejects it.
3. **Authority 2** gives the final sign-off, and the entry becomes `COMPLETED`.
4. Every action is stored with the user's name and a timestamp, so the full history of any entry can be checked later.

## Features
- Secure login, logout and session checking
- Role-based access: each role sees only what it is allowed to act on
- Budget monitoring that prevents over-allocation against the annual budget
- Strict sequential approval with signature and timestamp
- Reject and resubmit flow
- Audit trail of every creation, approval and rejection
- Searchable register with status and date filters

## Screenshots
| Login | Approver dashboard | Full register |
|---|---|---|
| ![Login](docs/screenshots/login.png) | ![Dashboard](docs/screenshots/authority_dashboard_pending.png) | ![Register](docs/screenshots/full_register.png) |

## Tech Stack
| Layer | Technology |
|---|---|
| Backend | FastAPI (Python) |
| Database | MySQL |
| ORM | SQLAlchemy |
| Frontend | Jinja2 templates, HTML, CSS |

## Architecture
```
Frontend (Jinja2) → FastAPI → CRUD layer → SQLAlchemy ORM → MySQL
```

## Database Design
| Table | Purpose |
|---|---|
| `User` | Credentials, roles and profiles |
| `AnnualBudget` | Departmental budgets, allocated amounts and remaining balances |
| `Entry` | Individual approval requests and their current status |
| `AuditLog` | Detailed trail of all workflow actions |

## Run Locally
```bash
git clone https://github.com/anshi-kaa/budget-approval.git
cd budget-approval
pip install -r requirements.txt
# create a MySQL database and add your credentials to a .env file (see .env.example)
python -m scripts.check_db      # confirms the database connection
python seed_users.py            # creates demo users
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000

**Demo accounts (local testing only):**

| Role | Email | Password |
|---|---|---|
| Initiator | initiator@test.com | Admin@123 |
| Authority 1 | authority1@test.com | Admin@123 |
| Authority 2 | authority2@test.com | Admin@123 |

## Deployment
Built for small teams (under 10 users) on a local network, so there is no public live demo. Please see the demo video and screenshots above.

## Credits
Idea, workflow design and frontend by Anshika Singh.
Backend built with help from [Akash Kanwar](https://github.com/mxrci580).
