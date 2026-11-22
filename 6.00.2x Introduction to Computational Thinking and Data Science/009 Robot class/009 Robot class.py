# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 21:38:04 2026

@author: Xuan
"""

import math
import random

from ps2 import Position

class RectangularRoom(object):
    def __init__(self, width, height):
        """
        Initializing the object
        """
        self.width = width
        self.height = height
        self.cleanedTiles = set()

    def cleanTileAtPosition(self, pos):
        """
        Marking an appropriate tile as cleaned when a robot moves to a given
        position (casting floats to ints - and/or the function math.floor -
        may be useful to you here)
        """
        m = int(math.floor(pos.getX()))
        n = int(math.floor(pos.getY()))
        self.cleanedTiles.add((m, n))

    def isTileCleaned(self, m, n):
        """
        Determining if a given tile has been cleaned
        """
        return (m, n) in self.cleanedTiles

    def getNumTiles(self):
        """
        Determining how many tiles there are in the room
        """
        return self.width * self.height

    def getNumCleanedTiles(self):
        """
        Determining how many cleaned tiles there are in the room
        """
        return len(self.cleanedTiles)

    def getRandomPosition(self):
        """
        Getting a random position in the room
        """
        x = random.random() * self.width
        y = random.random() * self.height
        return Position(x, y)

    def isPositionInRoom(self, pos):
        """
        Determining if a given position is in the room
        """
        return 0 <= pos.getX() < self.width and 0 <= pos.getY() < self.height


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
        raise NotImplementedError