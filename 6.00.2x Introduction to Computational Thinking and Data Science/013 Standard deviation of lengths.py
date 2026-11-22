# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 21:51:17 2026

@author: Xuan
"""

import math

def stdDevOfLengths(L):
    """
    L: a list of strings

    returns:
        float, the standard deviation of the lengths of the strings,
        or NaN if L is empty.
    """
    if len(L) == 0:
        return float('NaN')
    lengths = [len(s) for s in L]
    mean = sum(lengths) / len(lengths)
    return math.sqrt(sum((t - mean) ** 2 for t in lengths) / len(lengths))