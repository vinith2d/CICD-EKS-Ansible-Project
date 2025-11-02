from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', message="Hello from EKS Flask App via CI/CD Pipeline!")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
