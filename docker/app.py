from flask import Flask

app = Flask(_name_)

@app.route("/")
def hello():
    return "DevOps CI/CD Pipeline funcionando!"

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
