#    ██╗███████╗ █████╗  █████╗  ██████╗    ██╗
#    ██║██╔════╝██╔══██╗██╔══██╗██╔════╝    ██║
#    ██║███████╗███████║███████║██║         ██║
#    ██║╚════██║██╔══██║██╔══██║██║         ██║ 
#    ██║███████║██║  ██║██║  ██║╚██████╗    ██║ ██║
#    ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝    ╚═╝  

#################################################
#   I built this simple Python program in order to learn Python syntax while trying to show simple trigonometry
#   concepts in order to prepare myself for my math exam in the same time (LOL).
#   This code obviously is not of good quality but I put it here to come back in the time and see my progress. Thank you!
#################################################

import matplotlib.pyplot as plt
import numpy as np

#Create four grids
fig, (ax1, ax2, ax3, ax4) = plt.subplots(1, 4)


#Utils functions
def trigAx(ax):
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    ax.grid(True)

def sinAx(ax):
    ax.set_xlim(0, 2 * np.pi)  #one iteration of sinus function is 2pi rads
    ax.set_ylim(-1.5, 1.5)  #sin normally varies between -1 and 1 (if no parameters in function to alter this)
    ax.grid(True)

def cosAx(ax):
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.5, 1.5)
    ax.grid(True)

def tanAx(ax):
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-50, 50)
    ax.grid(True)

#Loop for drawing again infinitely
a = 0.5
b = 1
c = 0
d = 0
while True:
    multiplier = 0
    theta = 0
    res = 100
    #Loop for each drawing
    while (multiplier < 2):
        ax1.cla()
        ax2.cla()
        ax3.cla()
        ax4.cla()
        trigAx(ax1)
        sinAx(ax2)
        cosAx(ax3)
        tanAx(ax4)
        multiplier += 0.01
        theta = np.linspace(0, multiplier * np.pi, res)
        redpoint = theta[theta.size-1]

        # calculating coordinates of points in curve
        xCurve = np.cos(theta)
        yCurve = np.sin(theta)

        # parameters for sin curve observation
        sinCurve = a * np.sin(b * theta + c) + d

        # calculating coordinates of a point on the curve to draw a red point
        xPoint = np.cos(redpoint)
        yPoint = np.sin(redpoint)

        # circumference
        ax1.plot(xCurve ,yCurve)

        # circumference progress point
        ax1.plot(xPoint, yPoint, 'ro', markersize=2)
        
        # circle ray
        ax1.plot([0, xPoint], [0, yPoint], 'y')

        # vertical line
        ax1.plot([xPoint, xPoint], [yPoint, 0], 'b')

        # horizontal line
        ax1.plot([xPoint, 0], [yPoint, yPoint], 'g')

        #DRAWS A SIN FUNCTION
        # theta: because 2pi rads (length of sin function iteration) = 360 degrees
        # yCurve: because it's the value of Y in function of X which is represented in the function
        # as a straight line but in reality represents "along the circumference"
        ax2.plot(theta, sinCurve)

        #DRAWS A COS FUNCTION
        # theta: because 2pi rads (length of sin function iteration) = 360 degrees
        #xCurve: because it's the value of X axis in function of Y which is represented in the cos function
        # as a straight line but in reality represents "along the circumference"
        # Not starting at the same point because instead of starting at 0 X starts at a value of 1
        ax3.plot(theta, xCurve)

        #DRAWS A TAN FUNCTION
        tanCurve = np.tan(theta)
        tanCurve[np.abs(tanCurve) > 10] = np.nan
        ax4.plot(theta, tanCurve)

        # pause for the user to admire the work
        plt.pause(0.01)