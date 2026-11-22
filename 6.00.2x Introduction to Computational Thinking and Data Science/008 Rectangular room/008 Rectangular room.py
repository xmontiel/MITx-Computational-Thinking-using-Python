# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 21:24:56 2026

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