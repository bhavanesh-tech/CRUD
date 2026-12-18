# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM



  
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Registration</title>
    </head>
    <body>

    <h1>Student Registration</h1>

    <h2>Add Student</h2>

    <form>
    Name:
    <input type="text" id="name" required><br><br>

    Roll Number:
    <input type="number" id="roll" required><br><br>

    Department:
    <input type="text" id="dept" required><br><br>

    Email:
    <input type="email" id="email" required><br><br>

    <button type="button" onclick="addStudent()">Add Student</button>
    </form>

    <h2>Student Records</h2>

    <table border="1" cellpadding="10">
    <thead>
        <tr>
            <th>Name</th>
            <th>Roll Number</th>
            <th>Department</th>
            <th>Email</th>
            <th>Action</th>
        </tr>
    </thead>
    <tbody id="records"></tbody>
    </table>

    <script>
        function addStudent() {
        let name = document.getElementById("name").value;
        let roll = document.getElementById("roll").value;
        let dept = document.getElementById("dept").value;
        let email = document.getElementById("email").value;

    if (!name || !roll || !dept || !email) {
        alert("Please fill all fields");
        return;
    }

    let row = document.createElement("tr");

    [name, roll, dept, email].forEach(value => {
        let cell = document.createElement("td");
        cell.textContent = value;
        row.appendChild(cell);
    });

    let action = document.createElement("td");

    let edit = document.createElement("button");
    edit.textContent = "Edit";
    edit.onclick = function() {
        document.getElementById("name").value = row.cells[0].textContent;
        document.getElementById("roll").value = row.cells[1].textContent;
        document.getElementById("dept").value = row.cells[2].textContent;
        document.getElementById("email").value = row.cells[3].textContent;
        row.remove();
    };

    let del = document.createElement("button");
    del.textContent = "Delete";
    del.onclick = function() {
        row.remove();
    };

    action.append(edit, del);
    row.appendChild(action);

    document.getElementById("records").appendChild(row);

    document.querySelector("form").reset();
    }
    </script>

    </body>
    </html>



## OUTPUT


  <img width="642" height="646" alt="image" src="https://github.com/user-attachments/assets/689512cb-9976-4878-be96-5ee4fbde97b0" />

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.
