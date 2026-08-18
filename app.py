from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = 'super_secret_key_here'  # مفتاح سري ضروري لتشغيل الجلسات (Sessions)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/guest_login', methods=['POST'])
def guest_login():
    # إنشاء اسم ضيف عشوائي في حال عدم إدخال اسم
    guest_name = request.form.get('username')
    if not guest_name:
        guest_name = f"ضيف_{random.randint(1000, 9999)}"
    
    session['user'] = guest_name
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run()
