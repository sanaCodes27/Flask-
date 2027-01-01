from flask import Flask, jsonify, make_response, redirect, request, url_for

app = Flask(__name__)

# Temporary in-memory student records (replaced by SQLite in Section 5)
STUDENTS = [
    {'id': 1, 'name': 'Aarav Sharma', 'course': 'Python & Flask'},
    {'id': 2, 'name': 'Riya Verma', 'course': 'Data Science'},
]


@app.route('/')
def home():
    return redirect(url_for('list_students'))


@app.route('/students')
def list_students():
    items = ''.join(
        f"<li><a href='{url_for('student_detail', student_id=s['id'])}'>"
        f"{s['name']}</a> — {s['course']}</li>"
        for s in STUDENTS
    )
    return f"<h1>Students ({len(STUDENTS)})</h1><ul>{items}</ul><a href='{url_for('quick_add')}'>+ Quick Add</a>"


@app.route('/students/<int:student_id>')
def student_detail(student_id):
    student = next((s for s in STUDENTS if s['id'] == student_id), None)
    if not student:
        return make_response(f'Student #{student_id} not found', 404)
    return f"<h2>{student['name']}</h2><p>Course: {student['course']}</p><a href='{url_for('list_students')}'>Back</a>"


@app.route('/search')
def search_students():
    query = request.args.get('q', '').strip().lower()
    matches = [s['name'] for s in STUDENTS if query in s['name'].lower() or query in s['course'].lower()]
    return jsonify({'query': query, 'count': len(matches), 'matches': matches})


@app.route('/quick-add', methods=['GET', 'POST'])
def quick_add():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        course = request.form.get('course', 'Python Backend').strip()
        if name:
            STUDENTS.append({'id': len(STUDENTS) + 1, 'name': name, 'course': course})
        return redirect(url_for('list_students'))
    return (
        '<form method="POST">'
        '<input name="name" placeholder="Student Name" required> '
        '<input name="course" placeholder="Course" required> '
        '<button type="submit">Add</button></form>'
    )


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
