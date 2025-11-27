from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return '<h1>Hello World :)</h1>'


# greet route with optional name
@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"<h2>Hello {name}!</h2>"


# Celsius → Fahrenheit conversion function
def c_to_f(celsius: float) -> float:
    return celsius * 9.0 / 5 + 32


# route for conversion
@app.route('/convert/<celsius>')
def convert_temperature(celsius):
    try:
        celsius = float(celsius)
        fahrenheit = c_to_f(celsius)
        return f"<p>{celsius}°C = {fahrenheit:.2f}°F</p>"
    except ValueError:
        return "<p>Invalid number. Try: /convert/36</p>"


if __name__ == '__main__':
    app.run(debug=True)   # debug=True 方便开发
