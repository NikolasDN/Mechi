import hmac
import os

from flask import Flask, abort, render_template, Response, request
# import numpy as np
# import cv2
# Raspberry Pi camera module (requires picamera package, developed by Miguel Grinberg)
from camera_pi import Camera
from gpiozero import LEDBoard

# cap = cv2.VideoCapture(-1)

leds = LEDBoard(0, 1, 2, 3, 4, pwm=False, active_high=False, initial_value=False, pin_factory=None)# LEDBoard(17, 18, 15, 27)
#my_message = "Started";

app = Flask(__name__, static_url_path='/static')

CONTROL_TOKEN = os.environ.get('MECHI_CONTROL_TOKEN')
if not CONTROL_TOKEN:
    raise RuntimeError('MECHI_CONTROL_TOKEN must be set')


def is_authorized():
    supplied = request.headers.get('Authorization', '')
    if supplied.startswith('Bearer '):
        supplied = supplied[7:]
    if not supplied:
        supplied = request.args.get('token', '')
    return hmac.compare_digest(supplied, CONTROL_TOKEN)


def require_authorization():
    if not is_authorized():
        abort(401)

# def get_frame():
#     while(cap.isOpened()):
#         ret, frame = cap.read()
#         if ret==True:
#             #frame = cv2.flip(frame,0)
#             return frame

@app.route('/')
def index():
    """Video streaming home page."""
    require_authorization()
    return render_template('index.html', control_token=CONTROL_TOKEN)

# @app.route('/static/assets/<path:path>')
# def send_js(path):
#     return send_from_directory('static/assets/', path)

@app.route("/switchlight/", methods=['POST'])
def switchlight():
    require_authorization()
    #Moving forward code
    #my_message = "Green!"
    print('Green!')
    leds[0].toggle()
    return "Nothing"

@app.route("/press/<int:nr>", methods=['POST'])
def press(nr):
    require_authorization()
    print('press!')
    if nr not in range(4):
        abort(404)
    if nr == 0:
        leds[0].on()
        leds[1].on()
        leds[2].off()
        leds[3].on()
        leds[4].off()
    if nr == 1:
        leds[0].on()
        leds[1].on()
        leds[2].off()
        leds[3].off()
        leds[4].on()
    if nr == 2:
        leds[0].on()
        leds[1].off()
        leds[2].on()
        leds[3].on()
        leds[4].off()
    if nr == 3:
        leds[0].on()
        leds[1].off()
        leds[2].on()
        leds[3].off()
        leds[4].on()
    return "Nothing"

@app.route("/release", methods=['POST'])
def release():
    require_authorization()
    print('release!')
    # leds[int(nr)].off()
    leds[0].off()
    leds[1].off()
    leds[2].off()
    leds[3].off()
    leds[4].off()
    return "Nothing"

def gen(camera):
    """Video streaming generator function."""
    while True:
        frame = camera.get_frame()
        yield (b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    """Video streaming route. Put this in the src attribute of an img tag."""
    require_authorization()
    return Response(gen(Camera()),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=False, threaded=True)