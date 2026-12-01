# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 17:14:28 2026

@author: Xuan
"""

# Enter your definition for simulationWithDrug in this box 
import pylab
from ps3b import ResistantVirus, TreatedPatient

def simulationWithDrug(numViruses, maxPop, maxBirthProb, clearProb, resistances,
                       mutProb, numTrials):
    totalPop = [0.0] * 300
    resistPop = [0.0] * 300

    for trial in range(numTrials):
        viruses = [ResistantVirus(maxBirthProb, clearProb, dict(resistances),
                                  mutProb)
                   for _ in range(numViruses)]
        patient = TreatedPatient(viruses, maxPop)

        for step in range(300):
            if step == 150:
                patient.addPrescription('guttagonol')
            patient.update()
            totalPop[step] += patient.getTotalPop()
            resistPop[step] += patient.getResistPop(['guttagonol'])

    avgTotal = [x / numTrials for x in totalPop]
    avgResist = [x / numTrials for x in resistPop]

    pylab.plot(avgTotal, label="Total virus population")
    pylab.plot(avgResist, label="Guttagonol-resistant virus population")
    pylab.title("ResistantVirus simulation")
    pylab.xlabel("Time Steps")
    pylab.ylabel("Average Virus Population")
    pylab.legend(loc="best")
    pylab.show()