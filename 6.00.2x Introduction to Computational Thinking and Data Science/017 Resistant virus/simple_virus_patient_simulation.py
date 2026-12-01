# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 16:30:52 2026

@author: Xuan
"""

# Enter your definitions for the SimpleVirus and Patient classes in this box. 

from ps3b import NoChildException
import random

class SimpleVirus(object):
    def __init__(self, maxBirthProb, clearProb):
        self.maxBirthProb = maxBirthProb
        self.clearProb = clearProb

    def getMaxBirthProb(self):
        return self.maxBirthProb

    def getClearProb(self):
        return self.clearProb

    def doesClear(self):
        return random.random() < self.clearProb

    def reproduce(self, popDensity):
        if random.random() < self.maxBirthProb * (1 - popDensity):
            return SimpleVirus(self.maxBirthProb, self.clearProb)
        raise NoChildException()


class Patient(object):
    def __init__(self, viruses, maxPop):
        self.viruses = viruses
        self.maxPop = maxPop

    def getViruses(self):
        return self.viruses

    def getMaxPop(self):
        return self.maxPop

    def getTotalPop(self):
        return len(self.viruses)

    def update(self):
        survivors = [v for v in self.viruses if not v.doesClear()]
        popDensity = len(survivors) / float(self.maxPop)
        newViruses = list(survivors)
        for virus in survivors:
            try:
                newViruses.append(virus.reproduce(popDensity))
            except NoChildException:
                pass
        self.viruses = newViruses
        return len(self.viruses)