from pysimverse import Drone;
import time;

#variable declarations
left_right = 200;
up_down = -20;
forward_backward = 117;
yaw = 4; #this is the rotation of the drone itself


#drone take off
drone = Drone();
drone.connect();
drone.take_off();
drone.set_rotation_speed(250);
#drone.move_up(30); #for safety


#the main loop
while True :
    drone.send_rc_control(left_right,0,0,0);
    time.sleep(1);
    drone.send_rc_control(0,forward_backward,0,0);
    time.sleep(2);
    break;


drone.land();