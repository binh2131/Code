from flask import render_template,request,redirect
from flask_login import login_user
from eapp import app,dao, login

app.config['SECRET_KEY'] = 'my_secret_key_123456'

@app.route('/')
def index():

    categories = dao.load_categories()


    products = dao.load_products(cate_id=request.args.get('category_id'),kw=request.args.get('kw'),page=request.args.get('page'))

    return render_template('index.html',categories=categories, products=products)

@app.route('/login', methods=['post'])
def login_process():
    username = request.form.get('username')
    password = request.form.get('password')
    user = dao.auth_user(username=username,password=password)

    if user:
        login_user(user=user)

    next = request.args.get('next')
    return redirect(next if next else '/admin')




@login.user_loader
def load_users(id):
    return dao.get_user_by_id(id)

@app.route('/login')
def login_view():
    return render_template('login.html')


@app.route('/reg')
def reg_view():
    return render_template('reg.html')

@app.context_processor
def common_responses():
    categories = [
        {"id": 1, "name": "Mobile"},
        {"id": 2, "name": "Tablet"},
        {"id": 3, "name": "Laptop"}
    ]
    return {'categories': categories}

if __name__ == '__main__':
    from eapp import admin
    with app.app_context():
        app.run(debug=True)