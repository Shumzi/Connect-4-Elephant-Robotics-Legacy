# @author  : Zhu ZhenDong
# @time    : 2023-07-06 10-45-08
# @function:
# @version :

import sys
import os

sys.path.append(os.getcwd())

import time
from pymycobot import MyCobot
from pymycobot.genre import Coord
from core.ArmInterface import ArmInterface
from interaction import select_com

com = select_com()

robot = ArmInterface(com, 1000000)
robot.send_angles(robot.angle_table["recovery"], robot.ARM_SPEED)
time.sleep(3)

for i in range(7):
    robot.send_coords(robot.chess_table[i], robot.ARM_SPEED)
    robot.send_coords(robot.drop_table[i], robot.ARM_SPEED_PRECISE,1)
    robot.send_coords(robot.chess_table[i], robot.ARM_SPEED_PRECISE,1)

time.sleep(2) 
robot.send_angles(robot.angle_table["recovery"], robot.ARM_SPEED)
time.sleep(3)
robot.send_angles(robot.angle_table["prepare"], robot.ARM_SPEED)
time.sleep(3)
robot.send_coords(robot.angle_table["stack-apro-R"], robot.ARM_SPEED)
robot.send_coords(robot.angle_table["stack-hover-R"], robot.ARM_SPEED,1)
robot.send_coords(robot.angle_table["stack-apro-R"], robot.ARM_SPEED,1)
time.sleep(3)
robot.send_angles(robot.angle_table["prepare"], robot.ARM_SPEED)
time.sleep(3)
robot.send_coords(robot.angle_table["stack-apro-L"], robot.ARM_SPEED,0)
robot.send_coords(robot.angle_table["stack-hover-L"], robot.ARM_SPEED,1)
robot.send_coords(robot.angle_table["stack-apro-L"], robot.ARM_SPEED,1)
time.sleep(3)
robot.send_angles(robot.angle_table["prepare"], robot.ARM_SPEED)
time.sleep(3)
robot.send_coords(robot.angle_table["handover-window"], robot.ARM_SPEED,0)
robot.send_coords(robot.angle_table["in-window"], robot.ARM_SPEED,1)
robot.send_coords(robot.angle_table["handover-window"], robot.ARM_SPEED,1)
time.sleep(2)   
robot.send_angles(robot.angle_table["recovery"], robot.ARM_SPEED)
time.sleep(3)
