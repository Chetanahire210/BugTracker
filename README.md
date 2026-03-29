# 🐞 BugTracker Pro

A full-featured **Bug Tracking System** built with Django, implementing a real-world software development workflow with role-based access control, analytics dashboard, notifications, and REST APIs.

---

## 🚀 Overview

BugTracker Pro simulates how modern development teams manage bugs across different roles such as **Managers, Developers, and Testers**.

It provides a structured workflow from **bug creation → assignment → resolution → verification**, ensuring accountability and transparency throughout the lifecycle.

---

## ✨ Key Features

### 👥 Role-Based Access Control

* **Manager**

  * Create and manage projects
  * Assign bugs to developers
  * Monitor overall progress

* **Developer**

  * View assigned bugs only
  * Update bug status (In Progress → Resolved)
  * Submit resolution comments & files

* **Tester**

  * Report bugs
  * Verify fixes
  * Approve or reject with feedback

---

### 🔄 Complete Bug Lifecycle

```text
Tester → Creates Bug  
Manager → Assigns Bug  
Developer → Resolves Bug  
Tester → Verifies (Approve / Reject)
```

---

### 📊 Dashboard & Analytics

* Total Bugs, Open Bugs, Closed/Resolved Bugs
* Status distribution using **Bar Chart**
* Priority distribution using **Doughnut Chart**
* Role-based dashboard view

---

### 🧾 Activity Timeline

Each bug maintains a complete history:

* Bug created
* Assigned to developer
* Status updates
* Resolution submission
* Verification outcome

---

### 💬 Comments & File Handling

* Developers can:

  * Submit resolution comments
  * Upload files (fix proof, screenshots, logs)

* Testers can:

  * Provide rejection feedback

* 📂 **File Preview Support**

  * Attachments can be viewed directly instead of only downloading

---

### 🔔 Notification System

* Real-time notifications for:

  * Bug assignment
  * Status updates
  * Resolution submissions
  * Verification results

* 📧 **Email Notifications**

  * Users receive email alerts for important actions

---

### 🔍 Search, Filter & Pagination

* Search bugs and projects
* Filter by:

  * Status
  * Priority
* Pagination for better performance

---

### 🌐 REST API Integration

```bash
GET /projects/api/
GET /bugs/api/
```

* Fetch project and bug data in JSON format
* Enables integration with external systems or frontend frameworks

---

## 🖼️ Screenshots

### 🔐 Login Page

![Login](screenshots/01_login_page.png)

### 📊 Dashboard Overview

![Dashboard](screenshots/02_dashboard_overview.png)

### 📁 Project List

![Projects](screenshots/03_project_list.png)

### 🐞 Bug List

![Bugs](screenshots/04_bug_list.png)

### ➕ Create Bug

![Create Bug](screenshots/05_create_bug.png)

### 👨‍💻 Assign Bug

![Assign Bug](screenshots/06_assign_bug.png)

### 🔄 Update Status

![Update Status](screenshots/07_update_status.png)

### 📄 Bug Detail

![Bug Detail](screenshots/08_bug_detail.png)

### 🔔 Notifications

![Notifications](screenshots/09_notifications.png)

### 🌐 API Bug List

![API](screenshots/10_api_bug_list.png)

---

## 🛠️ Tech Stack

* **Backend:** Django
* **Frontend:** HTML, CSS, Bootstrap
* **Database:** SQLite
* **API:** Django-based REST endpoints

---

## ⚙️ Installation & Setup

```bash
# Clone repository
git clone https://github.com/Chetanahire210/bugtracker.git

# Navigate into project
cd bugtracker

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver
```

---

## 🔐 User Setup

Create admin user:

```bash
python manage.py createsuperuser
```

Assign roles manually:

* Manager
* Developer
* Tester

---

## 📌 Highlights

* ✔ Real-world bug tracking workflow
* ✔ Role-based system (Manager, Developer, Tester)
* ✔ Email notification system
* ✔ Activity timeline tracking
* ✔ REST API support
* ✔ Clean and professional UI

---

## 🎯 Future Enhancements

* JWT Authentication for API
* Real-time updates using WebSockets
* Advanced reporting & analytics

---

## 👨‍💻 Author

**Chetan Ahire**

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
