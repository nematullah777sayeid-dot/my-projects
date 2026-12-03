import random
class RobotSensor:
    def read_distance(self):
       distance = random.uniform(10.0, 100.0)
       return distance

robot = RobotSensor()
print(robot.read_distance())


for i in range(5):
    current_distance = robot.read_distance()
    print(f'Reading {i+1}: Distance is {current_distance:.2f} cm')
    if current_distance < 30.0:
        print('Warning! Obstacle detected! Stop robot.')
    else:
        print('Path is clear')
