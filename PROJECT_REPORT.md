# STUDENTHUB — STUDENT RECORD MANAGEMENT SYSTEM

## Title Page
**Project Title:** StudentHub — Student Record Management System  
**Project Type:** Mini Project  
**Technology:** Python, Flask, SQLite, HTML, CSS  
**Submitted by:** [Student Name]  
**Course / Class:** [Course / Year]  
**College:** [College Name]  
**Academic Year:** [Academic Year]  
**Project Guide:** [Guide Name]

## Index

# INDEX

| Sr. No. | Contents | Page No. |
|---:|---|:---:|
|  | **CHAPTER 1: INTRODUCTION** |  |
| 1.1 | Abstract | ____ |
| 1.2 | Existing System and Need for System | ____ |
| 1.3 | Scope of System | ____ |
| 1.4 | Operating Environment: Hardware and Software | ____ |
| 1.5 | Brief Description of Technology Used | ____ |
|  | **CHAPTER 2: PROPOSED SYSTEM** |  |
| 2.1 | Feasibility Study | ____ |
| 2.2 | Objectives of the Proposed System | ____ |
| 2.3 | Users of the System | ____ |
|  | **CHAPTER 3: ANALYSIS AND DESIGN** |  |
| 3.1 | Entity Relationship Diagram (ERD) | ____ |
| 3.2 | Class Diagram | ____ |
| 3.3 | Use Case Diagram | ____ |
| 3.4 | Activity Diagram | ____ |
| 3.5 | Sequence Diagram | ____ |
| 3.6 | Component Diagram | ____ |
| 3.7 | Module and Hierarchy Diagram | ____ |
| 3.8 | Table Design | ____ |
| 3.9 | Data Dictionary | ____ |
| 3.10 | Sample Input and Output Screens (minimum 5 valid records) | ____ |
|  | **CHAPTER 4: CODING** |  |
| 4.1 | Sample Code | ____ |
|  | **CHAPTER 5: LIMITATIONS OF SYSTEM** |  |
| 5.1 | Current Limitations | ____ |
|  | **CHAPTER 6: PROPOSED ENHANCEMENTS** |  |
| 6.1 | Future Enhancements | ____ |
|  | **CHAPTER 7: CONCLUSION** |  |
| 7.1 | Conclusion | ____ |
|  | **CHAPTER 8: BIBLIOGRAPHY** |  |
| 8.1 | References | ____ |

**Note:** Page numbers are left blank intentionally. Fill them in after arranging the report in MS Word and finalizing page breaks. Make sure every listed section is included in the final report and that screenshots show real, valid project data.


## Certificate
This is to certify that [Student Name] has completed the mini project titled “StudentHub — Student Record Management System” under the guidance of [Guide Name].

## Acknowledgement
I thank my project guide and faculty for their guidance. This project helped me learn web application development and database integration.

## Abstract
StudentHub is a web-based Student Record Management System developed using Python Flask, SQLite, HTML, and CSS. It provides a simple interface to add, view, search, edit, and delete student records. Each record contains a name, unique roll number, course, academic year, and optional contact information. SQLite stores data persistently, and dashboard cards summarize student totals by year group.

## 1. Introduction
Educational institutions maintain student information for academic and administrative purposes. Manual records can be difficult to search and update. A digital system can organize student information and make record operations easier.

## 2. Problem Statement
Manual record keeping can cause duplicate records, slow searching, and difficulty updating information. A database-driven application can store and manage records in a structured way.

## 3. Objectives
- Add student records.
- View and search records.
- Edit student information.
- Delete records.
- Prevent duplicate roll numbers.
- Store records in SQLite.
- Display summary statistics.

## 4. Scope
This is a local educational prototype. It does not include authentication, attendance, marks, fees, or public deployment security.

## 5. Requirements
Hardware: computer with approximately 4 GB RAM or more. Software: Python 3.10+, Flask, SQLite, browser, and optionally VS Code.

## 6. Technologies
Python (backend), Flask (web framework), SQLite (database), HTML (page structure), CSS (styling), SQL (CRUD operations).

## 7. Architecture
Browser → Flask routes (`app.py`) → database functions (`database.py`) → SQLite (`students.db`).

## 8. Database Design
Table `students`: `id` primary key, `name`, unique `roll_no`, `course`, `year` (1–6), optional `email`, optional `phone`, and `created_at`.

## 9. Modules
1. Dashboard and statistics.
2. Add student.
3. View/search records.
4. Edit record.
5. Delete record.
6. SQLite persistence.

## 10. Data Structures and Algorithms
Records are fetched from SQLite into a list of dictionaries. SQL `ORDER BY` sorts by name. Search checks name, roll number, course, and email with `LIKE`.

## 11. Complexity
Let n be the number of student records.
- Full listing: O(n) scan; sorting can be O(n log n).
- Search with leading-wildcard LIKE: typically O(n).
- Insert: average database cost depends on indexes and storage.
- Primary-key update/delete: typically O(log n) with a B-tree index.

## 12. Test Cases
| ID | Test | Expected result |
|---|---|---|
| T01 | Add valid student | Record appears |
| T02 | Leave required field blank | Validation message |
| T03 | Add duplicate roll number | Duplicate warning |
| T04 | Enter year outside 1–6 | Validation message |
| T05 | Search by name | Matching records appear |
| T06 | Edit course | Updated course appears |
| T07 | Delete record | Record is removed after confirmation |
| T08 | Restart app | Records remain in SQLite |

## 13. Screenshots
Capture dashboard, add form, saved record, search results, edit form, duplicate roll number warning, and running terminal using Windows Snipping Tool (`Win + Shift + S`).

## 14. Limitations
No login/access roles, attendance, marks, fees, or export. Demo secret key must be changed before deployment.

## 15. Future Enhancements
Secure login, attendance, marks, fee management, CSV/PDF export, pagination, backups, and secure deployment.

## 16. Conclusion
StudentHub demonstrates student record management with Python, Flask, and SQLite. Its CRUD operations and search provide a foundation for a larger academic management system.

## References
1. https://docs.python.org/3/
2. https://flask.palletsprojects.com/
3. https://www.sqlite.org/docs.html
4. https://developer.mozilla.org/
