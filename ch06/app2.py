from flask import Flask
import RPi.GPIO as GPIO
import atexit

app = Flask(__name__)

LED = 8
GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED, GPIO.OUT, initial=GPIO.LOW)
atexit.register(GPIO.cleanup)

@app.route("/")
def index():
    return "LED 제어: /led/on, /led/off"

@app.route("/led/on")
def led_on():
    GPIO.output(LED, GPIO.HIGH)
    return "LED ON"

@app.route("/led/off")
def led_off():
    GPIO.output(LED, GPIO.LOW)
    return "LED OFF"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
