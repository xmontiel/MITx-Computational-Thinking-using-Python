# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 10:42:52 2026

@author: Xuan
"""

import random
def noReplacementSimulation(numTrials):
    '''
    Runs numTrials trials of a Monte Carlo simulation of drawing 3 balls
    out of a bucket containing 3 red and 3 green balls. Balls are not
    replaced once drawn.

    Returns the a decimal - the fraction of times 3 balls of the same
    color were drawn.
    '''
    # Your code here
    sameColor = 0
    for _ in range(numTrials):
        bucket = ['R', 'R', 'R', 'G', 'G', 'G']
        draw = random.sample(bucket, 3)
        if draw[0] == draw[1] == draw[2]:
            sameColor += 1
    return sameColor / float(numTrials)