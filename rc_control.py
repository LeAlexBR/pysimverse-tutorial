from pysimverse import Drone;
import time;

#variable declarations
left_right = 30;
up_down = 15;
forward_backward = 12;
yaw = 4; #this is the rotation of the drone itself


#drone take off
drone = Drone();
drone.connect();
drone.take_off();

drone.move_up(45); #for safety


#the main loop
while True :
    drone.set_rotation_speed(60);
    drone.send_rc_control(0, forward_backward,0,0,6);



#drone lands
time.sleep(3);
drone.land();