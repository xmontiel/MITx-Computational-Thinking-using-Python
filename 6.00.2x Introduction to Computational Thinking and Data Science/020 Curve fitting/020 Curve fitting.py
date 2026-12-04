# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 20:20:28 2026

@author: Xuan
"""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

def generate_models(x, y, degs):

    models = []
    for deg in degs:
        models.append(np.polyfit(x, y, deg))
    return models