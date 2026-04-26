from pysimverse import Drone;
import time;
try :
    import keyboard;
except ImportError :
    print("keyboard package is required. Import failed");
    raise SystemExit(1);

#variable declarations
min_rc = -100;
max_rc = 100;
speed = 50;

def main():
    drone = Drone();
    drone.connect();
    drone.take_off(30,500);


"""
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
   



#drone lands
time.sleep(3);
drone.land();
"""