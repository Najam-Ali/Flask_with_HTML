from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Renders an HTML file from the 'templates' folder
    return render_template('index.html')
@app.route('/contect')
def contect():
    return render_template('contect.html')
@app.route('/services')
def services():
    return render_template('services.html')
@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)