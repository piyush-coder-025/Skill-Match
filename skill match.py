import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
import re

# ==========================================================
# SKILL MATCH - STUDENT SKILL TRACKING SYSTEM
# Technologies: Python, Tkinter, MySQL
# ==========================================================

# DATABASE CONNECTION
# MYSQL DATABASE CONNECTION

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bumblebee",
    database="skillmatch_db"
)

cursor = conn.cursor()

# ==========================================================
# DATABASE TABLES
# ==========================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    college VARCHAR(150) NOT NULL,
    course VARCHAR(100) NOT NULL,
    semester INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS skills (
    skill_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(50) NOT NULL,
    skill_name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    level VARCHAR(50) NOT NULL,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id),
    UNIQUE(student_id, skill_name)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS achievements (
    achievement_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(50) NOT NULL,
    title VARCHAR(150) NOT NULL,
    achievement_type VARCHAR(100) NOT NULL,
    description TEXT,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS opportunities (
    opportunity_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    opportunity_type VARCHAR(100) NOT NULL,
    required_skills TEXT NOT NULL,
    description TEXT
)
""")

conn.commit()

# ==========================================================
# DEFAULT OPPORTUNITIES
# ==========================================================

cursor.execute("SELECT COUNT(*) FROM opportunities")

if cursor.fetchone()[0] == 0:
    default_opportunities = [
        (
            "Python Developer Internship",
            "Internship",
            "Python, SQL",
            "Practice Python programming and database development."
        ),
        (
            "Web Development Project",
            "Project",
            "HTML, CSS, JavaScript",
            "Build a responsive website."
        ),
        (
            "Data Analysis Training",
            "Learning",
            "Python, Excel, SQL",
            "Learn data analysis and data handling."
        ),
        (
            "Communication Workshop",
            "Learning",
            "Communication, Presentation",
            "Improve communication and presentation skills."
        ),
        (
            "Graphic Design Project",
            "Project",
            "Graphic Design, Creativity",
            "Create visual designs and digital artwork."
        ),
        (
            "Software Development Internship",
            "Internship",
            "Python, SQL, Problem Solving",
            "Develop software solutions and solve technical problems."
        )
    ]

    cursor.executemany("""
        INSERT INTO opportunities
        (title, opportunity_type, required_skills, description)
        VALUES (%s, %s, %s, %s)
    """, default_opportunities)

    conn.commit()

# ==========================================================
# APPLICATION WINDOW
# ==========================================================

root = tk.Tk()
root.title("SkillMatch - Student Skill Tracking System")
root.geometry("1100x750")
root.minsize(950, 650)
root.configure(bg="#F2F5FC")

# COLOURS
PRIMARY = "#263B80"
BACKGROUND = "#F2F5FC"
WHITE = "#FFFFFF"
TEXT = "#253047"
GREEN = "#16A085"
RED = "#D64545"

# ==========================================================
# HEADER
# ==========================================================

header = tk.Frame(root, bg=PRIMARY, height=100)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="SkillMatch",
    font=("Arial", 27, "bold"),
    bg=PRIMARY,
    fg=WHITE
).pack(pady=(12, 2))

tk.Label(
    header,
    text="STUDENT SKILL TRACKING SYSTEM",
    font=("Arial", 11, "bold"),
    bg=PRIMARY,
    fg="#DCE5FF"
).pack()

# ==========================================================
# STYLING
# ==========================================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TNotebook",
    background=BACKGROUND,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    padding=(15, 9),
    font=("Arial", 10, "bold")
)

style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28,
    background=WHITE,
    fieldbackground=WHITE
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    background="#DCE3F0"
)

# ==========================================================
# MAIN NOTEBOOK
# ==========================================================

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)

# ==========================================================
# TAB 1: STUDENT REGISTRATION
# ==========================================================

registration_tab = tk.Frame(notebook, bg=WHITE)

notebook.add(
    registration_tab,
    text="Student Registration"
)

tk.Label(
    registration_tab,
    text="Student Registration",
    font=("Arial", 22, "bold"),
    bg=WHITE,
    fg=PRIMARY
).pack(anchor="w", padx=30, pady=(25, 5))

tk.Label(
    registration_tab,
    text="Enter the student's academic information.",
    font=("Arial", 10),
    bg=WHITE,
    fg="#667085"
).pack(anchor="w", padx=30, pady=(0, 15))

registration_form = tk.Frame(
    registration_tab,
    bg=WHITE
)

registration_form.pack(
    fill="x",
    padx=30,
    pady=5
)

registration_form.columnconfigure(1, weight=1)
registration_form.columnconfigure(3, weight=1)

student_entries = {}

student_fields = [
    ("Student ID", "student_id"),
    ("Full Name", "name"),
    ("Email Address", "email"),
    ("College Name", "college"),
    ("Academic Course", "course"),
    ("Semester", "semester")
]

for index, (label_text, key) in enumerate(student_fields):

    row = index // 2
    col = (index % 2) * 2

    tk.Label(
        registration_form,
        text=label_text,
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEXT
    ).grid(
        row=row * 2,
        column=col,
        sticky="w",
        padx=(0, 12),
        pady=(12, 5)
    )

    entry = tk.Entry(
        registration_form,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )

    entry.grid(
        row=row * 2 + 1,
        column=col,
        columnspan=2,
        sticky="ew",
        padx=(0, 20),
        ipady=7,
        pady=(0, 5)
    )

    student_entries[key] = entry


def clear_registration():

    for entry in student_entries.values():
        entry.delete(0, tk.END)

    student_entries["student_id"].focus_set()


def register_student():

    student_id = student_entries["student_id"].get().strip()
    name = student_entries["name"].get().strip()
    email = student_entries["email"].get().strip()
    college = student_entries["college"].get().strip()
    course = student_entries["course"].get().strip()
    semester_text = student_entries["semester"].get().strip()

    if not all([
        student_id, name, email,
        college, course, semester_text
    ]):
        messagebox.showerror(
            "Missing Information",
            "Please fill in all fields."
        )
        return

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        messagebox.showerror(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    try:
        semester = int(semester_text)

        if not 1 <= semester <= 12:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Semester",
            "Enter a semester number between 1 and 12."
        )
        return

    try:
        cursor.execute("""
            INSERT INTO students
            (student_id, name, email, college, course, semester)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            student_id,
            name,
            email,
            college,
            course,
            semester
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        clear_registration()
        refresh_students()
        refresh_student_dropdowns()
        refresh_dashboard()

    except mysql.connector.IntegrityError:
        conn.rollback()
        messagebox.showerror(
            "Duplicate Student ID",
            "This Student ID already exists."
        )

    except mysql.connector.Error as error:
        conn.rollback()

        messagebox.showerror(
            "Database Error",
            str(error)
        )


registration_buttons = tk.Frame(
    registration_tab,
    bg=WHITE
)

registration_buttons.pack(
    anchor="w",
    padx=30,
    pady=25
)

tk.Button(
    registration_buttons,
    text="Register Student",
    command=register_student,
    bg=GREEN,
    fg=WHITE,
    activebackground="#138D75",
    font=("Arial", 11, "bold"),
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10
).pack(side="left", padx=(0, 10))

tk.Button(
    registration_buttons,
    text="Clear Form",
    command=clear_registration,
    bg="#E8ECF5",
    fg=PRIMARY,
    font=("Arial", 11, "bold"),
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10
).pack(side="left")

# ==========================================================
# TAB 2: STUDENT RECORDS
# ==========================================================

students_tab = tk.Frame(notebook, bg=BACKGROUND)

notebook.add(
    students_tab,
    text="Student Records"
)

tk.Label(
    students_tab,
    text="Registered Students",
    font=("Arial", 20, "bold"),
    bg=BACKGROUND,
    fg=PRIMARY
).pack(anchor="w", padx=15, pady=(15, 8))

student_columns = (
    "student_id",
    "name",
    "email",
    "college",
    "course",
    "semester"
)

student_tree = ttk.Treeview(
    students_tab,
    columns=student_columns,
    show="headings"
)

student_headings = {
    "student_id": "Student ID",
    "name": "Name",
    "email": "Email",
    "college": "College",
    "course": "Course",
    "semester": "Semester"
}

student_widths = {
    "student_id": 100,
    "name": 130,
    "email": 180,
    "college": 180,
    "course": 130,
    "semester": 80
}

for column in student_columns:

    student_tree.heading(
        column,
        text=student_headings[column]
    )

    student_tree.column(
        column,
        width=student_widths[column],
        anchor="center"
    )

student_scrollbar = ttk.Scrollbar(
    students_tab,
    orient="vertical",
    command=student_tree.yview
)

student_tree.configure(
    yscrollcommand=student_scrollbar.set
)

student_tree.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(15, 0),
    pady=10
)

student_scrollbar.pack(
    side="right",
    fill="y",
    padx=(0, 15),
    pady=10
)


def refresh_students():

    for item in student_tree.get_children():
        student_tree.delete(item)

    cursor.execute("""
        SELECT student_id, name, email,
               college, course, semester
        FROM students
        ORDER BY name
    """)

    for row in cursor.fetchall():
        student_tree.insert("", tk.END, values=row)


# ==========================================================
# TAB 3: SKILL MANAGEMENT
# ==========================================================

skills_tab = tk.Frame(notebook, bg=BACKGROUND)

notebook.add(
    skills_tab,
    text="Skill Management"
)

tk.Label(
    skills_tab,
    text="Manage Student Skills",
    font=("Arial", 20, "bold"),
    bg=BACKGROUND,
    fg=PRIMARY
).pack(anchor="w", padx=15, pady=(15, 5))

skill_form = tk.Frame(
    skills_tab,
    bg=WHITE,
    padx=15,
    pady=15
)

skill_form.pack(
    fill="x",
    padx=15,
    pady=10
)

tk.Label(
    skill_form,
    text="Student",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, sticky="w", padx=5, pady=5)

skill_student_var = tk.StringVar()

skill_student_combo = ttk.Combobox(
    skill_form,
    textvariable=skill_student_var,
    state="readonly",
    width=28
)

skill_student_combo.grid(
    row=1, column=0, padx=5, pady=5
)

tk.Label(
    skill_form,
    text="Skill Name",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=1, sticky="w", padx=5, pady=5)

skill_name_entry = tk.Entry(
    skill_form,
    font=("Arial", 10),
    width=25
)

skill_name_entry.grid(
    row=1, column=1, padx=5, pady=5
)

tk.Label(
    skill_form,
    text="Category",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=2, sticky="w", padx=5, pady=5)

skill_category_var = tk.StringVar(value="Technical")

skill_category_combo = ttk.Combobox(
    skill_form,
    textvariable=skill_category_var,
    values=[
        "Technical",
        "Communication",
        "Creative",
        "Professional"
    ],
    state="readonly",
    width=18
)

skill_category_combo.grid(
    row=1, column=2, padx=5, pady=5
)

tk.Label(
    skill_form,
    text="Skill Level",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=3, sticky="w", padx=5, pady=5)

skill_level_var = tk.StringVar(value="Beginner")

skill_level_combo = ttk.Combobox(
    skill_form,
    textvariable=skill_level_var,
    values=["Beginner", "Intermediate", "Advanced"],
    state="readonly",
    width=15
)

skill_level_combo.grid(
    row=1, column=3, padx=5, pady=5
)

skill_columns = (
    "skill_id",
    "student_id",
    "skill_name",
    "category",
    "level"
)

skill_tree = ttk.Treeview(
    skills_tab,
    columns=skill_columns,
    show="headings"
)

skill_heading_names = {
    "skill_id": "ID",
    "student_id": "Student ID",
    "skill_name": "Skill",
    "category": "Category",
    "level": "Level"
}

for column in skill_columns:

    skill_tree.heading(
        column,
        text=skill_heading_names[column]
    )

    skill_tree.column(
        column,
        width=150,
        anchor="center"
    )

skill_tree.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)


def refresh_student_dropdowns():

    cursor.execute("""
        SELECT student_id, name
        FROM students
        ORDER BY name
    """)

    students = cursor.fetchall()

    options = [
        f"{student_id} - {name}"
        for student_id, name in students
    ]

    skill_student_combo["values"] = options
    achievement_student_combo["values"] = options
    matching_student_combo["values"] = options

    if skill_student_var.get() not in options:
        skill_student_var.set("")

    if achievement_student_var.get() not in options:
        achievement_student_var.set("")

    if matching_student_var.get() not in options:
        matching_student_var.set("")


def refresh_skills():

    for item in skill_tree.get_children():
        skill_tree.delete(item)

    cursor.execute("""
        SELECT skill_id, student_id,
               skill_name, category, level
        FROM skills
        ORDER BY student_id, skill_name
    """)

    for row in cursor.fetchall():
        skill_tree.insert("", tk.END, values=row)


def add_skill():

    selected_student = skill_student_var.get()
    skill_name = skill_name_entry.get().strip()
    category = skill_category_var.get()
    level = skill_level_var.get()

    if not selected_student or not skill_name:
        messagebox.showerror(
            "Missing Information",
            "Select a student and enter a skill name."
        )
        return

    student_id = selected_student.split(" - ", 1)[0]

    try:
        cursor.execute(
            "SELECT 1 FROM skills WHERE student_id = %s AND lower(trim(skill_name)) = lower(trim(%s))",
            (student_id, skill_name)
        )
        if cursor.fetchone():
            messagebox.showerror(
                "Duplicate Skill",
                "This student already has this skill (ignoring letter case and extra spaces)."
            )
            return

        cursor.execute("""
            INSERT INTO skills
            (student_id, skill_name, category, level)
            VALUES (%s, %s, %s, %s)
        """, (
            student_id,
            skill_name,
            category,
            level
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Skill added successfully."
        )

        skill_name_entry.delete(0, tk.END)

        refresh_skills()
        refresh_dashboard()

    except mysql.connector.IntegrityError:
        conn.rollback()
        messagebox.showerror(
            "Duplicate Skill",
            "This student already has this skill."
        )

    except mysql.connector.Error as error:
        conn.rollback()

        messagebox.showerror(
            "Database Error",
            str(error)
        )


def delete_skill():

    selected = skill_tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select Skill",
            "Select a skill record to delete."
        )
        return

    values = skill_tree.item(selected[0], "values")
    skill_id = values[0]

    if not messagebox.askyesno(
        "Confirm Delete",
        "Delete the selected skill?"
    ):
        return

    try:
        cursor.execute(
            "DELETE FROM skills WHERE skill_id = %s",
            (skill_id,)
        )

        conn.commit()

        refresh_skills()
        refresh_dashboard()

    except mysql.connector.Error as error:
        conn.rollback()
        messagebox.showerror("Database Error", str(error))


skill_buttons = tk.Frame(
    skills_tab,
    bg=BACKGROUND
)

skill_buttons.pack(
    fill="x",
    padx=15,
    pady=(0, 15)
)

tk.Button(
    skill_buttons,
    text="Add Skill",
    command=add_skill,
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=18,
    pady=8
).pack(side="left", padx=(0, 10))

tk.Button(
    skill_buttons,
    text="Delete Selected Skill",
    command=delete_skill,
    bg=RED,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=18,
    pady=8
).pack(side="left")

# ==========================================================
# TAB 4: ACHIEVEMENTS AND CERTIFICATIONS
# ==========================================================

achievements_tab = tk.Frame(
    notebook,
    bg=BACKGROUND
)

notebook.add(
    achievements_tab,
    text="Achievements"
)

tk.Label(
    achievements_tab,
    text="Achievements and Certifications",
    font=("Arial", 20, "bold"),
    bg=BACKGROUND,
    fg=PRIMARY
).pack(anchor="w", padx=15, pady=(15, 5))

achievement_form = tk.Frame(
    achievements_tab,
    bg=WHITE,
    padx=15,
    pady=15
)

achievement_form.pack(
    fill="x",
    padx=15,
    pady=10
)

tk.Label(
    achievement_form,
    text="Student",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, sticky="w", padx=5, pady=5)

achievement_student_var = tk.StringVar()

achievement_student_combo = ttk.Combobox(
    achievement_form,
    textvariable=achievement_student_var,
    state="readonly",
    width=25
)

achievement_student_combo.grid(
    row=1, column=0, padx=5, pady=5
)

tk.Label(
    achievement_form,
    text="Title",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=1, sticky="w", padx=5, pady=5)

achievement_title_entry = tk.Entry(
    achievement_form,
    font=("Arial", 10),
    width=25
)

achievement_title_entry.grid(
    row=1, column=1, padx=5, pady=5
)

tk.Label(
    achievement_form,
    text="Type",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=0, column=2, sticky="w", padx=5, pady=5)

achievement_type_var = tk.StringVar(value="Certification")

achievement_type_combo = ttk.Combobox(
    achievement_form,
    textvariable=achievement_type_var,
    values=[
        "Certification",
        "Competition",
        "Award",
        "Project",
        "Other"
    ],
    state="readonly",
    width=18
)

achievement_type_combo.grid(
    row=1, column=2, padx=5, pady=5
)

tk.Label(
    achievement_form,
    text="Description",
    bg=WHITE,
    font=("Arial", 10, "bold")
).grid(row=2, column=0, sticky="w", padx=5, pady=5)

achievement_description_entry = tk.Entry(
    achievement_form,
    font=("Arial", 10),
    width=70
)

achievement_description_entry.grid(
    row=3,
    column=0,
    columnspan=3,
    sticky="ew",
    padx=5,
    pady=5
)

achievement_columns = (
    "achievement_id",
    "student_id",
    "title",
    "type",
    "description"
)

achievement_tree = ttk.Treeview(
    achievements_tab,
    columns=achievement_columns,
    show="headings"
)

achievement_headings = {
    "achievement_id": "ID",
    "student_id": "Student ID",
    "title": "Title",
    "type": "Type",
    "description": "Description"
}

achievement_widths = {
    "achievement_id": 50,
    "student_id": 100,
    "title": 180,
    "type": 120,
    "description": 400
}

for column in achievement_columns:

    achievement_tree.heading(
        column,
        text=achievement_headings[column]
    )

    achievement_tree.column(
        column,
        width=achievement_widths[column],
        anchor="center"
    )

achievement_tree.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)


def add_achievement():

    selected_student = achievement_student_var.get()
    title = achievement_title_entry.get().strip()
    achievement_type = achievement_type_var.get()
    description = achievement_description_entry.get().strip()

    if not selected_student or not title:
        messagebox.showerror(
            "Missing Information",
            "Select a student and enter the achievement title."
        )
        return

    student_id = selected_student.split(" - ", 1)[0]

    try:
        cursor.execute("""
            INSERT INTO achievements
            (student_id, title, achievement_type, description)
            VALUES (%s, %s, %s, %s)
        """, (
            student_id,
            title,
            achievement_type,
            description
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Achievement saved successfully."
        )

        achievement_title_entry.delete(0, tk.END)
        achievement_description_entry.delete(0, tk.END)

        refresh_achievements()
        refresh_dashboard()

    except mysql.connector.Error as error:
        conn.rollback()
        messagebox.showerror("Database Error", str(error))


def refresh_achievements():

    for item in achievement_tree.get_children():
        achievement_tree.delete(item)

    cursor.execute("""
        SELECT achievement_id, student_id,
               title, achievement_type, description
        FROM achievements
        ORDER BY achievement_id DESC
    """)

    for row in cursor.fetchall():
        achievement_tree.insert("", tk.END, values=row)


def delete_achievement():

    selected = achievement_tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select Achievement",
            "Select an achievement to delete."
        )
        return

    values = achievement_tree.item(selected[0], "values")
    achievement_id = values[0]

    if not messagebox.askyesno(
        "Confirm Delete",
        "Delete the selected achievement?"
    ):
        return

    try:
        cursor.execute("""
            DELETE FROM achievements
            WHERE achievement_id = %s
        """, (achievement_id,))

        conn.commit()

        refresh_achievements()
        refresh_dashboard()

    except mysql.connector.Error as error:
        conn.rollback()
        messagebox.showerror("Database Error", str(error))


achievement_buttons = tk.Frame(
    achievements_tab,
    bg=BACKGROUND
)

achievement_buttons.pack(
    fill="x",
    padx=15,
    pady=(0, 15)
)

tk.Button(
    achievement_buttons,
    text="Save Achievement",
    command=add_achievement,
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=18,
    pady=8
).pack(side="left", padx=(0, 10))

tk.Button(
    achievement_buttons,
    text="Delete Selected",
    command=delete_achievement,
    bg=RED,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=18,
    pady=8
).pack(side="left")

# ==========================================================
# TAB 5: SKILL GAP AND OPPORTUNITY MATCHING
# ==========================================================

matching_tab = tk.Frame(
    notebook,
    bg=BACKGROUND
)

notebook.add(
    matching_tab,
    text="Skill Matching"
)

tk.Label(
    matching_tab,
    text="Skill Gap and Opportunity Matching",
    font=("Arial", 20, "bold"),
    bg=BACKGROUND,
    fg=PRIMARY
).pack(anchor="w", padx=15, pady=(15, 5))

tk.Label(
    matching_tab,
    text=(
        "Select a student to compare their skills with "
        "the skills required for available opportunities."
    ),
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=TEXT
).pack(anchor="w", padx=15, pady=(0, 10))

matching_controls = tk.Frame(
    matching_tab,
    bg=WHITE,
    padx=15,
    pady=12
)

matching_controls.pack(
    fill="x",
    padx=15,
    pady=5
)

tk.Label(
    matching_controls,
    text="Select Student:",
    bg=WHITE,
    font=("Arial", 10, "bold")
).pack(side="left", padx=5)

matching_student_var = tk.StringVar()

matching_student_combo = ttk.Combobox(
    matching_controls,
    textvariable=matching_student_var,
    state="readonly",
    width=35
)

matching_student_combo.pack(
    side="left",
    padx=10
)

matching_columns = (
    "title",
    "type",
    "required",
    "matched",
    "missing",
    "status"
)

matching_tree = ttk.Treeview(
    matching_tab,
    columns=matching_columns,
    show="headings"
)

matching_headings = {
    "title": "Opportunity",
    "type": "Type",
    "required": "Required Skills",
    "matched": "Skills Matched",
    "missing": "Skill Gaps",
    "status": "Match"
}

matching_widths = {
    "title": 175,
    "type": 95,
    "required": 210,
    "matched": 160,
    "missing": 170,
    "status": 90
}

for column in matching_columns:

    matching_tree.heading(
        column,
        text=matching_headings[column]
    )

    matching_tree.column(
        column,
        width=matching_widths[column],
        anchor="center"
    )

matching_tree.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)


def match_opportunities():

    selected_student = matching_student_var.get()

    if not selected_student:
        messagebox.showwarning(
            "Select Student",
            "Please select a student first."
        )
        return

    student_id = selected_student.split(" - ", 1)[0]

    cursor.execute("""
        SELECT skill_name
        FROM skills
        WHERE student_id = %s
    """, (student_id,))

    student_skills = {
        row[0].strip().lower()
        for row in cursor.fetchall()
    }

    for item in matching_tree.get_children():
        matching_tree.delete(item)

    cursor.execute("""
        SELECT title, opportunity_type,
               required_skills, description
        FROM opportunities
        ORDER BY title
    """)

    opportunities = cursor.fetchall()

    for title, opportunity_type, required_text, description in opportunities:

        required_skills = [
            skill.strip()
            for skill in required_text.split(",")
            if skill.strip()
        ]

        matched_skills = [
            skill
            for skill in required_skills
            if skill.lower() in student_skills
        ]

        missing_skills = [
            skill
            for skill in required_skills
            if skill.lower() not in student_skills
        ]

        if required_skills:
            percentage = round(
                len(matched_skills) / len(required_skills) * 100
            )
        else:
            percentage = 0

        matched_text = ", ".join(matched_skills) or "None"
        missing_text = ", ".join(missing_skills) or "None"

        status = f"{percentage}%"

        matching_tree.insert(
            "",
            tk.END,
            values=(
                title,
                opportunity_type,
                required_text,
                matched_text,
                missing_text,
                status
            )
        )

    if not opportunities:
        messagebox.showinfo(
            "No Opportunities",
            "No opportunities have been added yet."
        )


tk.Button(
    matching_controls,
    text="Find Matches",
    command=match_opportunities,
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15,
    pady=7
).pack(side="left", padx=5)

# ==========================================================
# TAB 6: DASHBOARD
# ==========================================================

dashboard_tab = tk.Frame(
    notebook,
    bg=BACKGROUND
)

notebook.add(
    dashboard_tab,
    text="Dashboard"
)

tk.Label(
    dashboard_tab,
    text="SkillMatch Dashboard",
    font=("Arial", 23, "bold"),
    bg=BACKGROUND,
    fg=PRIMARY
).pack(anchor="w", padx=20, pady=(20, 5))

tk.Label(
    dashboard_tab,
    text="Overview of student registration and skill development.",
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=TEXT
).pack(anchor="w", padx=20, pady=(0, 20))

dashboard_cards = tk.Frame(
    dashboard_tab,
    bg=BACKGROUND
)

dashboard_cards.pack(
    fill="x",
    padx=15,
    pady=10
)

dashboard_values = {}

dashboard_card_info = [
    ("Total Students", "students"),
    ("Total Skills", "skills"),
    ("Achievements", "achievements"),
    ("Opportunities", "opportunities")
]

for title, key in dashboard_card_info:

    card = tk.Frame(
        dashboard_cards,
        bg=WHITE,
        padx=20,
        pady=20,
        highlightbackground="#DCE3F0",
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(pady=(0, 10))

    value_label = tk.Label(
        card,
        text="0",
        font=("Arial", 26, "bold"),
        bg=WHITE,
        fg=PRIMARY
    )

    value_label.pack()

    dashboard_values[key] = value_label


def refresh_dashboard():

    table_names = [
        "students",
        "skills",
        "achievements",
        "opportunities"
    ]

    for table_name in table_names:

        cursor.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        )

        count = cursor.fetchone()[0]

        dashboard_values[table_name].config(
            text=str(count)
        )


# ==========================================================
# APPLICATION FOOTER
# ==========================================================

footer = tk.Label(
    root,
    text="SkillMatch | Student Skill Tracking System",
    font=("Arial", 9),
    bg=BACKGROUND,
    fg="#667085"
)

footer.pack(pady=(0, 8))

# ==========================================================
# CLOSE APPLICATION
# ==========================================================

def close_application():
    try:
        conn.commit()
    except mysql.connector.Error as error:
        messagebox.showerror("Database Error", f"Could not save changes: {error}")
    finally:
        conn.close()
        root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_application
)

# ==========================================================
# INITIAL DATA REFRESH
# ==========================================================

refresh_students()
refresh_student_dropdowns()
refresh_skills()
refresh_achievements()
refresh_dashboard()

# ==========================================================
# START APPLICATION
# ==========================================================

root.mainloop()

