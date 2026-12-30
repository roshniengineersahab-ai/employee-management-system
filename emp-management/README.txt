EMPLOYEE MANAGEMENT SYSTEM
Python + MySQL + Tkinter

FILES
-----
app.py       - The user interface (window, form, buttons and employee table)
database.py  - MySQL connection and INSERT, UPDATE, DELETE, SELECT queries
requirements.txt - Python package required for MySQL connection

WHAT YOU NEED
-------------
1. Python installed on Windows.
2. MySQL Server 8.0 installed and running.
3. Your MySQL root password.

STEP 1: OPEN THE PROJECT
------------------------
Extract the ZIP file.
Open Command Prompt in the extracted employee_management_system folder.

STEP 2: INSTALL THE MYSQL CONNECTOR
-----------------------------------
Run:

    py -m pip install -r requirements.txt

This installs mysql-connector-python.
Tkinter is included with most standard Windows Python installations.

STEP 3: ADD YOUR MYSQL PASSWORD
-------------------------------
Open database.py in Notepad or VS Code.
Find this line:

    "password": "YOUR_MYSQL_PASSWORD",

Replace YOUR_MYSQL_PASSWORD with the password you use for MySQL root.
Keep the quotation marks. Example:

    "password": "my_mysql_password",

If your MySQL user is not root, change the "user" value too.

STEP 4: RUN THE PROJECT
-----------------------
In Command Prompt, run:

    py app.py

The program will automatically:
- Connect to MySQL on localhost.
- Create the employee_management database if it does not exist.
- Create the employees table if it does not exist.
- Open the Employee Management System window.

EMPLOYEE TABLE FIELDS
---------------------
employee_id   - Auto-generated primary key
employee_name - Employee name (required)
salary        - Salary (required)
department    - Department (required)
age           - Age (required)
gender        - Gender (required)

HOW TO USE THE UI
-----------------
ADD:
Enter all details and click Add Employee.

UPDATE:
Click an employee row in the table. Its details will appear in the form.
Change the required details and click Update Employee.

DELETE:
Click an employee row, then click Delete Employee and confirm.

CLEAR:
Click Clear to empty the form.

REFRESH:
Click Refresh to reload the employee list from MySQL.

HOW THE CONNECTION WORKS
------------------------
database.py uses:

    import mysql.connector

The connection settings point to your local MySQL server:
host = localhost
user = root
password = your MySQL password

The application uses parameterized SQL queries with %s placeholders.
This is safer than joining user input directly into SQL strings.

TROUBLESHOOTING
---------------
- Access denied for user 'root': check the password and username in database.py.
- Can't connect to MySQL server: make sure the MySQL80 Windows service is running.
- No module named mysql: run py -m pip install mysql-connector-python.
- No module named tkinter: repair/reinstall Python and include Tcl/Tk support.

NOTE
----
This is a beginner practice project. It is designed for local learning,
not production use. Do not use real employee personal or salary data
without adding proper security, access control and backups.
