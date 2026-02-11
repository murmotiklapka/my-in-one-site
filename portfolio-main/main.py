#Импорт
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

#Запуск страницы с контентом
@app.route('/')
def index():
    return render_template('index.html')


#Динамичные скиллы
@app.route('/', methods=['POST'])
def process_form():
    email = request.form.get('email')
    text = request.form.get('text')
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_db = request.form.get('button_db')
    button_html = request.form.get('button_html')

    if(button_python):
        return render_template('index.html', button_python=1)
    elif(button_discord):
        return render_template('index.html', button_discord=1)
    elif(button_db):
        return render_template('index.html', button_db=1)
    elif(button_html):
        return render_template('index.html', button_html=1)
    return email, text
if __name__ == "__main__":
    app.run(debug=True)