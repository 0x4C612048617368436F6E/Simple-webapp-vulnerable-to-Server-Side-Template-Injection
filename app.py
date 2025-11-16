from flask import Flask,request,render_template
from jinja2 import Template
app = Flask(__name__)

@app.route("/",methods=['GET'])
def root():
    return render_template("input.html")

@app.route("/input_process",methods=['POST'])
def input_process():
    if request.method == "POST":
        value = request.form["value"]
        print("User: "+ value)
        return Template(value).render()
    else:
        return render_template("input.html")

if __name__ == "__main__":
    app.run()