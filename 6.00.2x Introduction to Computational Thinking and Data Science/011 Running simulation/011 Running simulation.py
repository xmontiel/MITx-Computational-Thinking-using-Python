# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 21:39:50 2026

@author: Xuan
"""

import RectangularRoom

def runSimulation(num_robots, speed, width, height, min_coverage, num_trials,
                  robot_type):
    """
    Runs NUM_TRIALS trials of the simulation and returns the mean number
    of time-steps needed to clean the fraction MIN_COVERAGE of the room.

    The simulation is run with NUM_ROBOTS robots of type ROBOT_TYPE, each
    with speed SPEED, in a room of dimensions WIDTH x HEIGHT.
    """
    total_steps = 0
    for _ in range(num_trials):
        # Each trial starts with a new, completely dirty room
        room = RectangularRoom(width, height)
        robots = [robot_type(room, speed) for _ in range(num_robots)]
        steps = 0
        while room.getNumCleanedTiles() / room.getNumTiles() < min_coverage:
            # One time-step: every robot moves once
            for robot in robots:
                robot.updatePositionAndClean()
            steps += 1
        total_steps += steps
    return total_steps / num_trials