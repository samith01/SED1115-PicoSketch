"""
arm_angles.py - turns a knob position into shoulder and elbow servo
angles so the pen moves in straight X and Y lines.
No hardware code, so it can be tested on a laptop.
Owner: Ryan Hannum Horne
"""
from math import atan2, acos, cos, sin, sqrt, radians, degrees
from jig_settings import *


def pen_xy(pose):
    """
    Owner: Ryan Hannum Horne
    Inputs:  pose (tuple) - (shoulder, elbow) servo angles in degrees.
    Outputs: (x, y) tuple - pen position in mm, measured from the shoulder.
    Operation: forward kinematics. beta = ELBOW_ZERO - elbow, then
               x = ARM_MM*cos(s) + ARM_MM*cos(s + beta),
               y = ARM_MM*sin(s) + ARM_MM*sin(s + beta).
    """
    shoulder = radians(pose[0])
    beta = radians(ELBOW_ZERO - pose[1])

    x = ARM_MM * cos(shoulder) + ARM_MM * cos(shoulder + beta)
    y = ARM_MM * sin(shoulder) + ARM_MM * sin(shoulder + beta)
    return x, y


def servo_angles(x_fraction, y_fraction):
    """
    Owner: Samith Fernando
    Inputs:  x_fraction, y_fraction (float 0.0 to 1.0) - how far along X and Y the pen
             should be (straight from knob()).
    Outputs: (shoulder, elbow) tuple - servo angles in degrees.
    Operation: 1. pen_xy() on HOME_POSE, X_MAX_POSE, Y_MAX_POSE gives the
                  3 corners of the drawing area.
               2. target = home + fx*(xmax - home) + fy*(ymax - home)
               3. AC is the shoulder-to-target distance. BAC comes from
                  the law of cosines, and beta = BAC + ACB.
               4. elbow = ELBOW_ZERO - beta. Check: (0,0) -> (20,30),
                  (1,0) -> (140,30), (0,1) -> (90,85).
    """
    # Find the three corners of the drawing area using forward kinematics.
    home_x, home_y = pen_xy(HOME_POSE)
    xmax_x, xmax_y = pen_xy(X_MAX_POSE)
    ymax_x, ymax_y = pen_xy(Y_MAX_POSE)

    # Mix the two knob values between the home, X, and Y corners.
    target_x = home_x + x_fraction * (xmax_x - home_x) + y_fraction * (ymax_x - home_x)
    target_y = home_y + x_fraction * (xmax_y - home_y) + y_fraction * (ymax_y - home_y)

    # AC is the distance from shoulder point A to pen point C.
    AC = sqrt(target_x * target_x + target_y * target_y)

    # Triangle ABC has two equal arm sides La and Lb. Use the law of
    # cosines to find BAC; ACB equals BAC because both arm lengths are equal.
    cosine_BAC = (AC * AC + ARM_MM * ARM_MM - ARM_MM * ARM_MM) / (
        2 * ARM_MM * AC
    )
    cosine_BAC = max(-1.0, min(1.0, cosine_BAC))
    BAC = degrees(acos(cosine_BAC))
    ACB = BAC
    beta = BAC + ACB

    # Alpha is the shoulder direction after subtracting BAC from the
    # direction of AC. It is converted to the servo's 0 to 360 degree range.
    alpha = degrees(atan2(target_y, target_x)) - BAC
    shoulder_servo_angle = alpha

    # Convert a negative shoulder angle into the servo's 0 to 360 degree range.
    if shoulder_servo_angle < 0:
        shoulder_servo_angle += 360

    elbow_servo_angle = ELBOW_ZERO - beta
    return shoulder_servo_angle, elbow_servo_angle
