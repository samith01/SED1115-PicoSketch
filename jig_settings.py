"""
jig_settings.py - constants for the PicoSketch brachiograph.
Owner: Samith Fernando
No functions: pin numbers and values we measured on the jig.
"""

# Input pins on the accessory board
X_POT_PIN = 26          # ADC0, horizontal knob
Y_POT_PIN = 27          # ADC1, vertical knob
PEN_SWITCH_PIN = 12     # wired with pull-down (1 = pressed)

# Raw knob range measured on the accessory board
KNOB_MIN = 320    #when knob turned all the way counter clock-wise
KNOB_MAX = 65535  #when knob turned all the way clock-wise

# Servo PWM pins on the accessory board
# Pin cooresponds to location where wires connecting board to servo are    
SHOULDER_PIN = 0    
ELBOW_PIN = 1
PEN_PIN = 2
SERVO_FREQ_HZ = 50

# Pen servo angles
PEN_UP_ANGLE = 0    #angle the servo regonizes for when we want pen NOT touching paper
PEN_DOWN_ANGLE = 30  #angle the servo regonizes for when we want pen touching paper

# Arm length (both arms are the same), mm
ARM_MM = 155.0

# Servo angles (shoulder, elbow) measured with the pen at 3 corners of
# the drawing area. arm_angles.py works out the paper from these.
HOME_POSE = (20, 30)    # pen at (0, 0), also where the arm parks
X_MAX_POSE = (140, 30)  # pen at the far end of X
Y_MAX_POSE = (90, 85)   # pen at the far end of Y

# elbow servo angle -> angle beta between the arm segments:
# beta = ELBOW_ZERO - elbow_servo_angle
# worked out from the 3 poses above so the X and Y lines come out square
ELBOW_ZERO = 184

LOOP_DELAY_MS = 20    #minimum time delay btw any function restarting/looping from beginning
