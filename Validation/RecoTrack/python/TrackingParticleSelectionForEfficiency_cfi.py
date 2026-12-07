import FWCore.ParameterSet.Config as cms

TrackingParticleSelectionForEfficiency = cms.PSet(
    lipTP = cms.double(30.0),
    chargedOnlyTP = cms.bool(True),
    stableOnlyTP = cms.bool(False),
    pdgIdTP = cms.vint32(),
    signalOnlyTP = cms.bool(False),
    intimeOnlyTP = cms.bool(True),
    minRapidityTP = cms.double(-2.5),
    minHitTP = cms.int32(0),
    ptMinTP = cms.double(0.005),
    ptMaxTP = cms.double(1e100),
    maxRapidityTP = cms.double(2.5),
    tipTP = cms.double(60),
    invertRapidityCutTP = cms.bool(False),
    maxPhi = cms.double(3.2),
    minPhi = cms.double(-3.2),
    applyTPSelToSimMatch = cms.bool(False)
)

TruthGraphParticleSelectionForEfficiency = cms.PSet(
    lipTGP = cms.double(30.0),
    chargedOnlyTGP = cms.bool(True),
    stableOnlyTGP = cms.bool(False),
    pdgIdTGP = cms.vint32(),
    signalOnlyTGP = cms.bool(False),
    intimeOnlyTGP = cms.bool(True),
    hasSimOnlyTGP = cms.bool(False),
    minRapidityTGP = cms.double(-2.5),
    minHitTGP = cms.int32(0),
    ptMinTGP = cms.double(0.005),
    ptMaxTGP = cms.double(1e100),
    maxRapidityTGP = cms.double(2.5),
    tipTGP = cms.double(60),
    invertRapidityCutTGP = cms.bool(False),
    maxPhiTGP = cms.double(3.2),
    minPhiTGP = cms.double(-3.2),
    applyTGPSelToSimMatch = cms.bool(False)
)

def _modifyForPhase1(pset):
    pset.minRapidityTP = -3
    pset.maxRapidityTP = 3

from Configuration.Eras.Modifier_phase1Pixel_cff import phase1Pixel
phase1Pixel.toModify(TrackingParticleSelectionForEfficiency, _modifyForPhase1)

def _modifyForPhase2(pset):
    pset.minRapidityTP = -4.5
    pset.maxRapidityTP = 4.5

from Configuration.Eras.Modifier_phase2_tracker_cff import phase2_tracker
phase2_tracker.toModify(TrackingParticleSelectionForEfficiency, _modifyForPhase2)

def _modifyForFastSim(pset):
    pset.stableOnlyTP = True

from Configuration.Eras.Modifier_fastSim_cff import fastSim
fastSim.toModify(TrackingParticleSelectionForEfficiency, _modifyForFastSim)


def _modifyForPhase1TG(pset):
    pset.minRapidityTGP = -3
    pset.maxRapidityTGP = 3

phase1Pixel.toModify(TruthGraphParticleSelectionForEfficiency, _modifyForPhase1TG)

def _modifyForPhase2TG(pset):
    pset.minRapidityTGP = -4.5
    pset.maxRapidityTGP = 4.5

phase2_tracker.toModify(TruthGraphParticleSelectionForEfficiency, _modifyForPhase2TG)

def _modifyForFastSimTG(pset):
    pset.stableOnlyTGP = True

fastSim.toModify(TruthGraphParticleSelectionForEfficiency, _modifyForFastSimTG)



