from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)   # ✅ FIXED

# Dummy student database
students = {
    "25ECE3058": "1234",
    "25ME3014": "LKD"
}
teachers = {
    "teacher": "admin123"
}
teachers = {
    "teacher": "admin123"
}
# Attendance storage
attendance_log = {}

# 🔹 Login Page
@app.route('/')
def home():
    return render_template('login.html')

# 🔹 Login Logic
@app.route('/login', methods=['POST'])
def login():
    roll = request.form['roll']
    password = request.form['password']

    if roll in students and students[roll] == password:
        return redirect(url_for('dashboard', roll=roll))
    elif roll in teachers and teachers[roll] == password:
        return redirect(url_for('generate_qr'))
    else:
        return "<h2>Invalid Login ❌</h2>"

# Dashboard
@app.route('/dashboard')
def dashboard():
    roll = request.args.get('roll')

    if not roll or roll not in students:
        return redirect('/')

    return render_template('dashboard.html', roll=roll)


# ✅ MOVE THIS OUTSIDE (important)
@app.route('/generate_qr')
def generate_qr():
    return render_template('qr_generator.html')

# 🔹 Mark Attendance (QR)
@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    roll = request.form.get('roll')
    qr_code = request.form.get('qr_code')

    if roll and qr_code:
        attendance_log[roll] = {
            "qr": qr_code,
            "time": datetime.now().strftime("%H:%M:%S")
        }

        return f"Attendance marked for {roll} at {attendance_log[roll]['time']} ✅"

    return "Error marking attendance ❌"
@app.route('/view_attendance')
def view_attendance():
    return render_template('attendance.html', data=attendance_log)
# 🔹 Logout
@app.route('/logout')
def logout():
    return redirect('/')

# 🔹 Run App
if __name__ == '__main__':   # ✅ FIXED
    app.run(host='0.0.0.0' , port=10000)