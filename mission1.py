from pysimverse import Drone;
import time;

#variable declarations
left_right = 600;
up_down = -25;
forward_backward = 650;
yaw = 4; #this is the rotation of the drone itself


#drone take off
drone = Drone();
drone.connect();
drone.take_off(45,300);
drone.set_rotation_speed(500);
#drone.move_up(30); #for safety


#the main loop
while True :
    drone.send_rc_control(left_right,0,0,0);
    time.sleep(0.35);
    drone.send_rc_control(0,forward_backward,up_down,0);
    time.sleep(0.35);
    break;


drone.land();