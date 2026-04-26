from pysimverse import Drone;
import time;

print("hello world");
count = 0;
# loops
while count < 5 :
    print(count);
    count += 1;

drone = Drone();
drone.connect();
drone.take_off();

time.sleep(2);
drone.move_up(30);
drone.move_forward(25);
