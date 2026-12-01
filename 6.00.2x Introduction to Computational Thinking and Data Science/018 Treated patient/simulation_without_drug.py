# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 16:47:58 2026

@author: Xuan
"""

# Enter your definition for simulationWithoutDrug in this box 

import pylab
from simple_virus_patient_simulation import SimpleVirus, Patient 

def simulationWithoutDrug(numViruses, maxPop, maxBirthProb, clearProb,
                          numTrials):

    totals = [0.0] * 300

    for trial in range(numTrials):
        viruses = [SimpleVirus(maxBirthProb, clearProb)
                   for _ in range(numViruses)]
        patient = Patient(viruses, maxPop)
        for step in range(300):
            totals[step] += patient.update()

    averages = [total / numTrials for total in totals]

    pylab.plot(averages, label="SimpleVirus")
    pylab.title("SimpleVirus simulation")
    pylab.xlabel("Time Steps")
    pylab.ylabel("Average Virus Population")
    pylab.legend(loc="best")
    pylab.show()