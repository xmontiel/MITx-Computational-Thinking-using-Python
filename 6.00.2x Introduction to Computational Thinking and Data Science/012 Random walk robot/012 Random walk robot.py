# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 21:39:50 2026

@author: Xuan
"""

import random

class Robot(object):
    def __init__(self, room, speed):
        """
        Initializing the object
        """
        self.room = room
        self.speed = speed
        self.position = room.getRandomPosition()
        self.direction = random.randrange(360)
        # The robot cleans the tile it starts on
        self.room.cleanTileAtPosition(self.position)

    def getRobotPosition(self):
        """
        Accessing the robot's position
        """
        return self.position

    def getRobotDirection(self):
        """
        Accessing the robot's direction
        """
        return self.direction

    def setRobotPosition(self, position):
        """
        Setting the robot's position
        """
        self.position = position

    def setRobotDirection(self, direction):
        """
        Setting the robot's direction
        """
        self.direction = direction

    def updatePositionAndClean(self):
        """
        Simulate the passage of a single time-step.

        Move the robot to a new position and mark the tile it is on as having
        been cleaned.
        """
        raise NotImplementedError # don't change this!


class RandomWalkRobot(Robot):
    """
    A RandomWalkRobot is a robot with the "random walk" movement strategy: it
    chooses a new direction at random at the end of each time-step.
    """
    def updatePositionAndClean(self):
        """
        Simulate the passage of a single time-step.

        Move the robot to a new position and mark the tile it is on as having
        been cleaned.
        """
        new_position = self.position.getNewPosition(self.direction, self.speed)
        if self.room.isPositionInRoom(new_position):
            self.setRobotPosition(new_position)
            self.room.cleanTileAtPosition(new_position)
        # New random direction at the end of EVERY time-step
        self.setRobotDirection(random.randrange(360))