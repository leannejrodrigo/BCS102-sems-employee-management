# SEMS — Simple Employee Management System

A file-based employee management system built in Python as a final lab assignment for **BCS102 – Introduction to Computing Science I**. It allows you to add, update, delete, search, and list employee records stored in a plain-text CSV file.

---

## Features

- **Add** a new employee (with duplicate ID detection)
- **Update** an existing employee's name, department, position, or salary
- **Delete** an employee record by ID
- **Search** employees by name, department, or position
- **List** all employees sorted alphabetically by last name

---

## Project Structure

```
sems/
├── sems.py        # Main program — all employee management functions
├── records.txt    # Data file — employee records stored as CSV
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.x (no external libraries required)

### Running the Program

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/sems.git
   cd sems
   ```

2. Make sure `records.txt` exists in the same directory as `sems.py`. A sample file is included.

3. Open `sems.py` and uncomment whichever function you want to call at the bottom of the file, for example:

   ```python
   add_employee("records.txt")
   ```

4. Run the script:
   ```bash
   python sems.py
   ```

---

## Data Format

Records are stored in `records.txt` as comma-separated values, one employee per line:

```
ID,Name,Department,Position,Salary
```

**Example:**
```
1001,aysha thasnim,cyber,student,23000
1002,leanne rodrigo,computer science,student,50000
```

---

## Function Reference

| Function | Parameters | Description |
|---|---|---|
| `add_employee(file)` | `file` — path to records file | Prompts for employee details and appends to file. Rejects duplicate IDs. |
| `update_employee(file, id_num)` | `file`, `id_num` — employee ID | Updates one field (name, department, position, or salary) for a given ID. |
| `delete_employee(file, id_num)` | `file`, `id_num` — employee ID | Removes the record matching the given ID. |
| `search_employee(file)` | `file` — path to records file | Searches records by name, department, or position. |
| `list_employees_by_lastname(file)` | `file` — path to records file | Prints all employees sorted alphabetically by last name. |

---

## Example Usage

```
# Adding an employee
Enter the Employee ID: 1007
Enter the Name: john smith
Enter the Department: finance
Enter the Position: analyst
Enter the Salary: 45000
employee added successfully.

# Searching by department
what do you want to search for??
options: 1,2,3
1.Name
2.Department
3.Position
enter: 2
enter the department: medicine
employee records in medicine:
1003,yasmin issa,medicine,dentist,10000
1006,jessica rodrigo,medicine,doctor,1000
```

---

## Concepts Used

- File I/O (`open`, `readlines`, `write`, `close`)
- Exception handling (`try`/`except`)
- String operations (`split`, `strip`, `lower`)
- List manipulation and sorting
- Control flow (`if/else`, `for` loops, `for/else`)

---

## Authors

- **Aysha Thasnim Ejaz** — Student ID: 20220002458
- **Leanne Jessica Rodrigo** — Student ID: 20210001983

BCS102 – Introduction to Computing Science I  
School of Engineering, Applied Sciences, and Technology
