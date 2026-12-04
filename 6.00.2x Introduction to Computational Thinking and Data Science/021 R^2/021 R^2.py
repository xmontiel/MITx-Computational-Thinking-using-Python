# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 20:20:28 2026

@author: Xuan
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

def r_squared(y, estimated):

    y = np.array(y)
    estimated = np.array(estimated)
    error = ((y - estimated) ** 2).sum()
    variability = ((y - y.mean()) ** 2).sum()
    return 1 - error / variability