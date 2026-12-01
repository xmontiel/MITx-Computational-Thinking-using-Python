# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 17:12:44 2026

@author: Xuan
"""

# Enter your definitions for the ResistantVirus and TreatedPatient classes in this box. 
import random
from ps3b import SimpleVirus, NoChildException, Patient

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


class TreatedPatient(Patient):
    def __init__(self, viruses, maxPop):
        Patient.__init__(self, viruses, maxPop)
        self.drugs = []

    def addPrescription(self, newDrug):
        if newDrug not in self.drugs:
            self.drugs.append(newDrug)

    def getPrescriptions(self):
        return self.drugs

    def getResistPop(self, drugResist):
        count = 0
        for virus in self.viruses:
            resistant = True
            for drug in drugResist:
                if not virus.isResistantTo(drug):
                    resistant = False
                    break
            if resistant:
                count += 1
        return count

    def update(self):
        survivors = [v for v in self.viruses if not v.doesClear()]
        popDensity = len(survivors) / float(self.maxPop)
        newViruses = list(survivors)
        for virus in survivors:
            try:
                newViruses.append(virus.reproduce(popDensity, self.drugs))
            except NoChildException:
                pass
        self.viruses = newViruses
        return len(self.viruses)