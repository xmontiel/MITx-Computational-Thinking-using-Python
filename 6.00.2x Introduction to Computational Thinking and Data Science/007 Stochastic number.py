# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 18:58:34 2026

@author: Xuan
"""

import random

def stochasticNumber():
    '''
    Stochastically generates and returns a uniformly distributed even number
    between 9 and 21
    '''
    # Your code here
    return random.randrange(10, 21, 2)