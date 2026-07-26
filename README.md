# Approval Register System
> **Enterprise Budget Approval Workflow using FastAPI & MySQL**

A role-based approval management system developed using **FastAPI**, **SQLAlchemy**, and **MySQL**. The application streamlines the approval process for budget requests through a multi-stage workflow while maintaining complete audit logs and role-based access control.

---

## 🚀 Features

- **Role-Based Authentication & Authorization**: Secure session-based authentication with distinct user roles.
- **Multi-Level Approval Workflow**: Structured state transitions from request to final completion.
- **Budget Tracking**: Real-time monitoring of annual budgets against entry allocations.
- **Audit Logging**: Comprehensive trace of all actions and state changes.
- **Dynamic Dashboard**: Responsive user interface for different roles.
- **Server-side Rendering**: Dynamic page generation using Jinja2 templates.

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| **FastAPI** | Backend Framework |
| **SQLAlchemy** | ORM |
| **MySQL** | Database |
| **Jinja2** | Server-side Templates |
| **HTML/CSS** | Frontend |
| **Passlib** | Password Hashing |
| **PyMySQL** | MySQL Connector |

---

## 🔄 Workflow

```mermaid
graph TD
    Initiator[Initiator: Submits Request] --> PENDING_AUTH1{PENDING_AUTH1}
    PENDING_AUTH1 -->|Approve| Authority1[Authority 1]
    PENDING_AUTH1 -->|Reject| Rejected[Rejected / Exit]
    Authority1 --> PENDING_AUTH2{PENDING_AUTH2}
    PENDING_AUTH2 -->|Approve| UnitHead[Unit Head]
    PENDING_AUTH2 -->|Reject| Rejected
    UnitHead -->|Approve| Completed((Completed))
    UnitHead -->|Reject| Rejected
```

> [!NOTE]
> Rejected requests immediately exit the workflow at any approval stage.

---

## 📂 Database Design

The system relies on the following key database models/entities:
- **User**: Stores user credentials, roles, and profiles.
- **AnnualBudget**: Tracks departmental budgets, allocated amounts, and remaining balances.
- **Entry**: Represents individual budget approval requests.
- **AuditLog**: Maintains a detailed audit trail of all workflow operations.

---

## 📸 Screenshots

### Login Page
![Login Page](docs/screenshots/login.png)

### Initiator Dashboard
![Initiator Dashboard](docs/screenshots/initiator_dashboard.png)

### Authority 1 Dashboard (Pending Approvals)
![Authority Dashboard](docs/screenshots/authority_dashboard_pending.png)

### Authority 2 / Unit Head Dashboard (Pending Approvals)
![Unit Head Dashboard](docs/screenshots/unit_head_dashboard_pending.png)

### Full Register Grid (Audit / Entry History)
![Full Register](docs/screenshots/full_register.png)

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd approval-register-system
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Seed the database with test users:**
   ```bash
   python seed_users.py
   ```

5. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

---

## 🔑 Test Credentials

| Role | Email | Password |
|---|---|---|
| **Initiator** | `akashkanwar@test.com` | `Admin@123` |
| **Authority 1** | `anshikasing@test.com` | `Admin@123` |
| **Unit Head** | `unithead@test.com` | `Admin@123` |

---

## 🏗️ Project Architecture

```
Frontend (Jinja2) ──► FastAPI ──► CRUD Layer ──► SQLAlchemy ORM ──► MySQL
```

---

## 🎯 Key Functionalities

- **Authentication & Session Management**: Secure user log-in, log-out, and active session checking.
- **Role Authorization**: Restricting resource access based on user role assignments.
- **Entry Creation**: Allowing initiators to request budget allocations.
- **Budget Monitoring**: Preventing over-allocation and tracking utilization.
- **Multi-Level Approval**: Sequential flow control between various authority levels.
- **Audit Trail**: Tracking creation, approval, and rejection history.
- **Workflow Management**: State changes governed by business logic.

---

## 🧠 Skills Demonstrated

- **Backend API Development**: Design and implementation of robust APIs with FastAPI.
- **Relational Database Design**: Schema architecture with SQLAlchemy ORM.
- **Authentication & Authorization**: Session-based auth and secure hashing with Passlib.
- **Workflow State Management**: Implementing multi-stage state transitions.
- **Jinja2 Server-side Rendering**: Dynamic and responsive UI templates.
- **Full-stack Integration**: End-to-end flow from frontend to database.
- **Debugging & Integration Testing**: Verification of system components and behaviors.

---

## 🔮 Future Improvements

- [ ] **Email Notifications**: Real-time alerts to authorities for pending approvals.
- [ ] **PDF Report Export**: Generate and download summaries of budget approvals.
- [ ] **Dashboard Analytics**: Visual representation of budget utilization and request statuses.
- [ ] **Admin Panel**: User-friendly UI to manage users, budgets, and workflow stages.
- [ ] **REST API**: Expose API endpoints for integration with external systems.
- [ ] **Docker Deployment**: Containerization of FastAPI app and MySQL database.
- [ ] **Unit & Integration Testing**: Achieve high test coverage across components.
- [ ] **CI/CD Pipeline**: Automate build, test, and deployment checks.
