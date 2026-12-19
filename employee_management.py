
import mysql.connector

try:
    # Step 1: Connect to MySQL
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rudhra@252627",
        database="employee_db"
    )

    if db.is_connected():
        print("Database connected successfully!")

    # Step 2: Create cursor
    cursor = db.cursor()
    print("Cursor created successfully!")

    # Step 3: CREATE - Insert employee
    employee_id = 101

    cursor.execute(
        "SELECT id FROM employees WHERE id = %s",
        (employee_id,)
    )

    if cursor.fetchone() is None:

        sql = """INSERT INTO employees
        (id, name, age, department, salary)
        VALUES (%s, %s, %s, %s, %s)"""

        values = (employee_id, "Arun", 25, "IT", 30000)

        cursor.execute(sql, values)
        db.commit()

        print("Employee inserted successfully!")

    else:
        print("Employee ID already exists!")

    # Step 4: READ - Display employees
    print("\nEmployee Records:")

    cursor.execute("SELECT * FROM employees")
    result = cursor.fetchall()

    for row in result:
        print(row)

    # Step 5: UPDATE - Update salary
    sql = "UPDATE employees SET salary = %s WHERE id = %s"
    values = (35000, employee_id)

    cursor.execute(sql, values)
    db.commit()

    print("\nEmployee updated successfully!")

    # Step 6: READ - Verify updated salary
    cursor.execute(
        "SELECT * FROM employees WHERE id = %s",
        (employee_id,)
    )

    print("Updated Record:", cursor.fetchone())

    # Step 7: DELETE - Delete employee
    sql = "DELETE FROM employees WHERE id = %s"
    values = (employee_id,)

    cursor.execute(sql, values)
    db.commit()

    print("\nEmployee deleted successfully!")

    # Step 8: Close connection
    cursor.close()
    db.close()

    print("Database connection closed!")

except mysql.connector.Error as error:
    print("Database Error:", error)
