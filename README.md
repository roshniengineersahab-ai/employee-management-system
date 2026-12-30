# employee-management-system
# 👨‍💼 Employee Management System

A simple desktop-based **Employee Management System** built with
**Python, Tkinter, and MySQL**. This application helps manage employee
records through an easy-to-use graphical interface.

It is a beginner-friendly project demonstrating how a Python desktop
application can connect to a MySQL database and perform CRUD operations.

------------------------------------------------------------------------

## ✨ Features

-   **Add employees** --- save new employee details to the database.
-   **View employees** --- display all employee records in a table.
-   **Update employees** --- select a record and edit its details.
-   **Delete employees** --- remove an employee record after
    confirmation.
-   **Refresh records** --- reload the employee table from MySQL.
-   **Input validation** --- checks required fields, salary, and age.
-   **Automatic database setup** --- creates the database and employees
    table if they do not already exist.

## 🛠️ Tech Stack

  Technology               Purpose
  ------------------------ ----------------------------------
  Python                   Application logic
  Tkinter                  Desktop graphical user interface
  MySQL                    Database and record storage
  mysql-connector-python   Connects Python to MySQL

## 📁 Project Structure

``` text
employee-management-system/
│
├── app.py             # Tkinter user interface and CRUD actions
├── database.py        # MySQL connection and database operations
└── README.md          # Project documentation
```

## 🗄️ Database Structure

The application creates a database named `employee_management` and a
table named `employees` automatically when it connects successfully.

**Table: `employees`**

  Column          Data type                          Description
  --------------- ---------------------------------- --------------------
  employee_id     INT, AUTO_INCREMENT, PRIMARY KEY   Unique employee ID
  employee_name   VARCHAR(100)                       Employee name
  salary          DECIMAL(10,2)                      Employee salary
  department      VARCHAR(100)                       Department
  age             INT                                Employee age
  gender          VARCHAR(20)                        Gender

## ⚙️ Installation & Setup

### 1. Install Python

Install Python 3 from [python.org](https://www.python.org/downloads/).

Verify the installation:

``` bash
python --version
```

### 2. Install MySQL

Install and start MySQL Server. Make sure the MySQL service is running
before launching the application.

### 3. Clone the repository

``` bash
git clone https://github.com/your-username/employee-management-system.git
cd employee-management-system
```

Replace `your-username` with your GitHub username and use your actual
repository URL.

### 4. Install the required Python package

``` bash
python -m pip install mysql-connector-python
```

Tkinter is generally included with standard Python installations. On
some Linux systems, it may need to be installed separately.

### 5. Configure the MySQL connection

Open `database.py` and update the connection settings to match your
local MySQL setup:

``` python
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "your_mysql_username",
    "password": "your_mysql_password",
    "use_pure": True
}
```

**Important:** Replace the example credentials with your own. Do not
upload real database passwords or other secrets to GitHub. For a public
or production project, use environment variables or a local
configuration file excluded from version control.

### 6. Run the application

From the project folder, execute:

``` bash
python app.py
```

The Employee Management System window should open. If the MySQL
connection is successful, the application will create the database and
table if necessary and load the existing employee records.

## 🖥️ How to Use

1.  Enter the employee's name, salary, department, age, and gender.
2.  Click **Add Employee** to save a new record.
3.  Select an employee from the table to load their details into the
    form.
4.  Edit the fields and click **Update Employee** to save changes.
5.  Select an employee and click **Delete Employee** to remove the
    record.
6.  Use **Refresh** to reload the records or **Clear** to reset the
    form.

## 📚 Concepts Demonstrated

-   Python functions and modules
-   Tkinter widgets, layouts, and event handling
-   Form handling and input validation
-   MySQL database and table creation
-   Python--MySQL connectivity
-   SQL `SELECT`, `INSERT`, `UPDATE`, and `DELETE`
-   Parameterized SQL queries
-   Exception handling

## 🚀 Possible Future Improvements

-   Employee search and filtering
-   Login and role-based access
-   Department-wise employee reports
-   Export employee records to CSV or Excel
-   Improved UI styling and dashboard statistics

## 👩‍💻 Author

**Roshni Barua**

------------------------------------------------------------------------

⭐ If you find this project useful, consider giving the repository a
star!
