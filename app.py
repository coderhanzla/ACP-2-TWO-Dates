from flask import Flask, render_template, request
from datetime import datetime


app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    date1 = request.form.get('date1')
    date2 = request.form.get('date2')


    d1 = datetime.strptime(date1, '%Y-%m-%d')
    d2 = datetime.strptime(date2, '%Y-%m-%d')


    diff = abs((d2 - d1).days)


    return render_template('result.html', date1=date1, date2=date2, diff=diff)
    



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
