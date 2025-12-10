from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yourdatabase.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key_here' # Для flash-сообщений
db = SQLAlchemy(app)

class YourModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f'<Entry {self.id}: {self.name}>'

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    submitted_name = "" # Переменная для хранения введенного значения

    if request.method == 'POST':
        submitted_name = request.form.get('name', '').strip() # Получаем значение и убираем лишние пробелы

        if submitted_name: # Если поле не пустое
            new_entry = YourModel(name=submitted_name)
            db.session.add(new_entry)
            db.session.commit()
            flash('Запись успешно добавлена!', 'success')
            # После успешного добавления, РЕДИРЕКТ на GET-запрос
            return redirect(url_for('home'))
        else:
            # Если поле было пустым, показываем сообщение об ошибке
            flash('Поля не могут быть пустыми.', 'error')
            # НЕ делаем редирект. Рендерим ту же страницу, 
            # чтобы форма оставалась заполненной (или пустой, если ничего не ввели)
            # и чтобы показать сообщение об ошибке.
            # Передаем submitted_name в шаблон, чтобы его можно было использовать в value=""
            entries = YourModel.query.all()
            return render_template('index.html', entries=entries, submitted_name=submitted_name)
            
    # Для GET-запросов (или после POST с ошибкой)
    entries = YourModel.query.all()
    # Для GET-запроса, submitted_name будет пустой, что нормально
    # Для POST с ошибкой, submitted_name будет содержать то, что было введено
    return render_template('index.html', entries=entries, submitted_name=submitted_name)

if __name__ == '__main__':
    app.run(debug=True)