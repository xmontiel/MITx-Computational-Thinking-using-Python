# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 16:56:10 2026

@author: Xuan
"""
# Enter your definition for the ResistantVirus class in this box.
import random
from ps3b import SimpleVirus, NoChildException

class ResistantVirus(SimpleVirus):
    def __init__(self, maxBirthProb, clearProb, resistances, mutProb):
        SimpleVirus.__init__(self, maxBirthProb, clearProb)
        self.resistances = resistances
        self.mutProb = mutProb

    def getResistances(self):
        return self.resistances

    def getMutProb(self):
        return self.mutProb

    def isResistantTo(self, drug):
        return self.resistances.get(drug, False)

    def reproduce(self, popDensity, activeDrugs):
        for drug in activeDrugs:
            if not self.isResistantTo(drug):
                raise NoChildException()
        if random.random() < self.maxBirthProb * (1 - popDensity):
            childResistances = {}
            for drug in self.resistances:
                if random.random() < self.mutProb:
                    childResistances[drug] = not self.resistances[drug]
                else:
                    childResistances[drug] = self.resistances[drug]
            return ResistantVirus(self.maxBirthProb, self.clearProb,
                                  childResistances, self.mutProb)
        raise NoChildException()