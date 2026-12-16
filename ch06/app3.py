from flask import Flask, request
import RPi.GPIO as GPIO

app = Flask(__name__)

LED = 8
GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED, GPIO.OUT, initial=GPIO.LOW)

def set_led(state):
    if state == "on":
        GPIO.output(LED, GPIO.HIGH)
        return "LED ON"
    elif state == "off":
        GPIO.output(LED, GPIO.LOW)
        return "LED OFF"
    else:
        return "error: on 또는 off만 됩니다"

@app.route("/led/<state>")
def led_path(state):
    return set_led(state)

@app.route("/led")
def led_query():
    state = request.args.get("state", "error")
    return set_led(state)

@app.route("/gpio/cleanup")
def gpio_cleanup():
    GPIO.cleanup()
    return "GPIO cleanup"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
