import FWCore.ParameterSet.Config as cms
from DQMServices.Core.DQMEDHarvester import DQMEDHarvester
from Configuration.Eras.Modifier_fastSim_cff import fastSim

def _addNoFlow(module):
    _noflowSeen = set()
    for eff in module.efficiency.value():
        tmp = eff.split(" ")
        if "cut" in tmp[0]:
            continue
        ind = -1
        if tmp[ind] == "fake" or tmp[ind] == "simpleratio":
            ind = -2
        if not tmp[ind] in _noflowSeen:
            module.noFlowDists.append(tmp[ind])
        if not tmp[ind-1] in _noflowSeen:
            module.noFlowDists.append(tmp[ind-1])

_defaultSubdirs = ["Tracking/Track/*", "Tracking/TrackTruthGraph/*", "Tracking/TrackTPPtLess09/*", "Tracking/TrackFromPV/*", "Tracking/TrackFromPVAllTP/*", "Tracking/TrackAllTPEffic/*", "Tracking/TrackBuilding/*","Tracking/TrackConversion/*", "Tracking/TrackGsf/*"]
_defaultSubdirsSummary = [e.replace("/*","") for e in _defaultSubdirs]

postProcessorTrack = DQMEDHarvester("DQMGenericClient",
    subDirs = cms.untracked.vstring(_defaultSubdirs),
    efficiency = cms.vstring(
    "effic_vs_eta 'Efficiency vs #eta' num_assoc(simToReco)_eta num_simul_eta",
    "effic_vs_pt 'Efficiency vs p_{T}' num_assoc(simToReco)_pT num_simul_pT",
#    "efficPtvseta 'Efficiency in p_{T}-#eta plane' num_assoc(simToReco)_pTvseta num_simul_pTvseta",
    "effic_vs_hit 'Efficiency vs hit' num_assoc(simToReco)_hit num_simul_hit",
    "effic_vs_layer 'Efficiency vs layer' num_assoc(simToReco)_layer num_simul_layer",
    "effic_vs_pixellayer 'Efficiency vs pixel layer' num_assoc(simToReco)_pixellayer num_simul_pixellayer",
    "effic_vs_3Dlayer 'Efficiency vs 3D layer' num_assoc(simToReco)_3Dlayer num_simul_3Dlayer",
    "effic_vs_pu 'Efficiency vs pu' num_assoc(simToReco)_pu num_simul_pu",
    "effic_vs_phi 'Efficiency vs #phi' num_assoc(simToReco)_phi num_simul_phi",
    "effic_vs_dxy 'Efficiency vs Dxy' num_assoc(simToReco)_dxy num_simul_dxy",
    "effic_vs_dz 'Efficiency vs Dz' num_assoc(simToReco)_dz num_simul_dz",
    "effic_vs_dxypv 'Efficiency vs Dxy(PV)' num_assoc(simToReco)_dxypv num_simul_dxypv",
    "effic_vs_dzpv 'Efficiency vs Dz(PV)' num_assoc(simToReco)_dzpv num_simul_dzpv",
    "effic_vs_dxypv_zoomed 'Efficiency vs Dxy(PV)' num_assoc(simToReco)_dxypv_zoomed num_simul_dxypv_zoomed",
    "effic_vs_dzpv_zoomed 'Efficiency vs Dz(PV)' num_assoc(simToReco)_dzpv_zoomed num_simul_dzpv_zoomed",

    "effic_vs_eta_TG 'Efficiency (TG) vs #eta' TG_num_assoc(simToReco)_eta TG_num_simul_eta",
    "effic_vs_pt_TG 'Efficiency (TG) vs p_{T}' TG_num_assoc(simToReco)_pT TG_num_simul_pT",
#    "effic_vs_pt_vs_eta_TG 'Efficiency (TG) in p_{T}-#eta plane' TG_num_assoc(simToReco)_pTvseta TG_num_simul_pTvseta",
    # "effic_vs_hit_TG 'Efficiency (TG) vs hit' TG_num_assoc(simToReco)_hit TG_num_simul_hit",
    # "effic_vs_layer_TG 'Efficiency (TG) vs layer' TG_num_assoc(simToReco)_layer TG_num_simul_layer",
    # "effic_vs_pixellayer_TG 'Efficiency (TG) vs pixel layer' TG_num_assoc(simToReco)_pixellayer TG_num_simul_pixellayer",
    # "effic_vs_3Dlayer_TG 'Efficiency (TG) vs 3D layer' TG_num_assoc(simToReco)_3Dlayer TG_num_simul_3Dlayer",
    "effic_vs_pu_TG 'Efficiency (TG) vs pu' TG_num_assoc(simToReco)_pu TG_num_simul_pu",
    "effic_vs_phi_TG 'Efficiency (TG) vs #phi' TG_num_assoc(simToReco)_phi TG_num_simul_phi",
    "effic_vs_dxy_TG 'Efficiency (TG) vs Dxy' TG_num_assoc(simToReco)_dxy TG_num_simul_dxy",
    "effic_vs_dz_TG 'Efficiency (TG) vs Dz' TG_num_assoc(simToReco)_dz TG_num_simul_dz",
    "effic_vs_dxypv_TG 'Efficiency (TG) vs Dxy(PV)' TG_num_assoc(simToReco)_dxypv TG_num_simul_dxypv",
    "effic_vs_dzpv_TG 'Efficiency (TG) vs Dz(PV)' TG_num_assoc(simToReco)_dzpv TG_num_simul_dzpv",
    "effic_vs_dxypv_zoomed_TG 'Efficiency (TG) vs Dxy(PV)' TG_num_assoc(simToReco)_dxypv_zoomed TG_num_simul_dxypv_zoomed",
    "effic_vs_dzpv_zoomed_TG 'Efficiency (TG) vs Dz(PV)' TG_num_assoc(simToReco)_dzpv_zoomed TG_num_simul_dzpv_zoomed",

    "duplicatesRate_eta 'Duplicates Rate vs #eta' num_duplicate_eta num_reco_eta",
    "duplicatesRate_pt 'Duplicates Rate vs p_{T}' num_duplicate_pT num_reco_pT",
#    "duplicatesRate_Ptvseta 'Duplicates Rate in (p_{T}-#eta) plane' num_duplicate_pTvseta num_reco_pTvseta",
    "duplicatesRate_hit 'Duplicates Rate vs hit' num_duplicate_hit num_reco_hit",
    "duplicatesRate_layer 'Duplicates Rate vs layer' num_duplicate_layer num_reco_layer",
    "duplicatesRate_pixellayer 'Duplicates Rate vs pixel layer' num_duplicate_pixellayer num_reco_pixellayer",
    "duplicatesRate_3Dlayer 'Duplicates Rate vs layer' num_duplicate_3Dlayer num_reco_3Dlayer",
    "duplicatesRate_pu 'Duplicates Rate vs pu' num_duplicate_pu num_reco_pu",
    "duplicatesRate_phi 'Duplicates Rate vs #phi' num_duplicate_phi num_reco_phi",
    "duplicatesRate_dxy 'Duplicates Rate vs Dxy' num_duplicate_dxy num_reco_dxy",
    "duplicatesRate_dz 'Duplicates Rate vs Dz' num_duplicate_dz num_reco_dz",
    "duplicatesRate_dxypv 'Duplicates Rate vs Dxy(PV)' num_duplicate_dxypv num_reco_dxypv",
    "duplicatesRate_dzpv 'Duplicates Rate vs Dz(PV)' num_duplicate_dzpv num_reco_dzpv",
    "duplicatesRate_dxypv_zoomed 'Duplicates Rate vs Dxy(PV)' num_duplicate_dxypv_zoomed num_reco_dxypv_zoomed",
    "duplicatesRate_dzpv_zoomed 'Duplicates Rate vs Dz(PV)' num_duplicate_dzpv_zoomed num_reco_dzpv_zoomed",
    "duplicatesRate_vertpos 'Duplicates Rate vs vertpos' num_duplicate_vertpos num_reco_vertpos",
    "duplicatesRate_zpos 'Duplicates Rate vs zpos' num_duplicate_zpos num_reco_zpos",
    "duplicatesRate_dr 'Duplicates Rate vs dr' num_duplicate_dr num_reco_dr",
    "duplicatesRate_drj 'Duplicates Rate vs dr (track,jet)' num_duplicate_drj num_reco_drj",
    "duplicatesRate_chi2 'Duplicates Rate vs normalized #chi^{2}' num_duplicate_chi2 num_reco_chi2",
    "duplicatesRate_seedingLayerSet 'Duplicates rate vs. seedingLayerSet' num_duplicate_seedingLayerSet num_reco_seedingLayerSet",
    "chargeMisIdRate_eta 'Charge MisID Rate vs #eta' num_chargemisid_eta num_reco_eta",
#    "chargeMisIdRate_Ptvseta 'Charge MisID Rate in (p_{T}-#eta) plane' num_chargemisid_pTvseta num_reco_pTvseta",
    "chargeMisIdRate_hit 'Charge MisID Rate vs hit' num_chargemisid_hit num_reco_hit",
    "chargeMisIdRate_layer 'Charge MisID Rate vs layer' num_chargemisid_hit num_reco_layer",
    "chargeMisIdRate_pixellayer 'Charge MisID Rate vs pixel layer' num_chargemisid_hit num_reco_pixellayer",
    "chargeMisIdRate_3Dlayer 'Charge MisID Rate vs 3Dlayer' num_chargemisid_hit num_reco_3Dlayer",
    "chargeMisIdRate_pu 'Charge MisID Rate vs pu' num_chargemisid_pu num_reco_pu",
    "chargeMisIdRate_phi 'Charge MisID Rate vs #phi' num_chargemisid_phi num_reco_phi",
    "chargeMisIdRate_dxy 'Charge MisID Rate vs Dxy' num_chargemisid_dxy num_reco_dxy",
    "chargeMisIdRate_dz 'Charge MisID Rate vs Dz' num_chargemisid_versus_dz num_reco_dz",
    "chargeMisIdRate_dxypv 'Charge MisID Rate vs Dxy(PV)' num_chargemisid_dxypv num_reco_dxypv",
    "chargeMisIdRate_dzpv 'Charge MisID Rate vs Dz(PV)' num_chargemisid_versus_dzpv num_reco_dzpv",
    "chargeMisIdRate_dxypv_zoomed 'Charge MisID Rate vs Dxy(PV)' num_chargemisid_dxypv_zoomed num_reco_dxypv_zoomed",
    "chargeMisIdRate_dzpv_zoomed 'Charge MisID Rate vs Dz(PV)' num_chargemisid_versus_dzpv_zoomed num_reco_dzpv_zoomed",
    "chargeMisIdRate_chi2 'Charge MisID Rate vs normalized #chi^{2}' num_chargemisid_chi2 num_reco_chi2",
    "effic_vs_vertpos 'Efficiency vs vertpos' num_assoc(simToReco)_vertpos num_simul_vertpos",
    "effic_vs_zpos 'Efficiency vs zpos' num_assoc(simToReco)_zpos num_simul_zpos",
    "effic_vs_dr 'Efficiency vs dr' num_assoc(simToReco)_dr num_simul_dr",
    "effic_vs_drj 'Efficiency vs dr (track,jet)' num_assoc(simToReco)_drj num_simul_drj",



    "duplicatesRate_eta_TG 'Duplicates Rate (TG) vs #eta' TG_num_duplicate_eta TG_num_reco_eta",
    "duplicatesRate_pt_TG 'Duplicates Rate (TG) vs p_{T}' TG_num_duplicate_pT TG_num_reco_pT",
#    "duplicatesRate_Ptvseta 'Duplicates Rate in (p_{T}-#eta) plane' num_duplicate_pTvseta num_reco_pTvseta",
    "duplicatesRate_hit_TG 'Duplicates Rate (TG) vs hit' TG_num_duplicate_hit TG_num_reco_hit",
    "duplicatesRate_layer_TG 'Duplicates Rate (TG) vs layer' TG_num_duplicate_layer TG_num_reco_layer",
    "duplicatesRate_pixellayer_TG 'Duplicates Rate (TG) vs pixel layer' TG_num_duplicate_pixellayer TG_num_reco_pixellayer",
    "duplicatesRate_3Dlayer_TG 'Duplicates Rate (TG) vs layer' TG_num_duplicate_3Dlayer TG_num_reco_3Dlayer",
    "duplicatesRate_pu_TG 'Duplicates Rate (TG) vs pu' TG_num_duplicate_pu TG_num_reco_pu",
    "duplicatesRate_phi_TG 'Duplicates Rate (TG) vs #phi' TG_num_duplicate_phi TG_num_reco_phi",
    "duplicatesRate_dxy_TG 'Duplicates Rate (TG) vs Dxy' TG_num_duplicate_dxy TG_num_reco_dxy",
    "duplicatesRate_dz_TG 'Duplicates Rate (TG) vs Dz' TG_num_duplicate_dz TG_num_reco_dz",
    "duplicatesRate_dxypv_TG 'Duplicates Rate (TG) vs Dxy(PV)' TG_num_duplicate_dxypv TG_num_reco_dxypv",
    "duplicatesRate_dzpv_TG 'Duplicates Rate (TG) vs Dz(PV)' TG_num_duplicate_dzpv TG_num_reco_dzpv",
    "duplicatesRate_dxypv_zoomed_TG 'Duplicates Rate (TG) vs Dxy(PV)' TG_num_duplicate_dxypv_zoomed TG_num_reco_dxypv_zoomed",
    "duplicatesRate_dzpv_zoomed_TG 'Duplicates Rate (TG) vs Dz(PV)' TG_num_duplicate_dzpv_zoomed TG_num_reco_dzpv_zoomed",
    "duplicatesRate_vertpos_TG 'Duplicates Rate (TG) vs vertpos' TG_num_duplicate_vertpos TG_num_reco_vertpos",
    "duplicatesRate_zpos_TG 'Duplicates Rate (TG) vs zpos' TG_num_duplicate_zpos TG_num_reco_zpos",
    "duplicatesRate_dr_TG 'Duplicates Rate (TG) vs dr' TG_num_duplicate_dr TG_num_reco_dr",
    "duplicatesRate_drj_TG 'Duplicates Rate (TG) vs dr (track,jet)' TG_num_duplicate_drj TG_num_reco_drj",
    "duplicatesRate_chi2_TG 'Duplicates Rate (TG) vs normalized #chi^{2}' TG_num_duplicate_chi2 TG_num_reco_chi2",
    "duplicatesRate_seedingLayerSet_TG 'Duplicates rate (TG) vs. seedingLayerSet' TG_num_duplicate_seedingLayerSet TG_num_reco_seedingLayerSet",
    "chargeMisIdRate_eta_TG 'Charge MisID Rate (TG) vs #eta' TG_num_chargemisid_eta TG_num_reco_eta",
#    "chargeMisIdRate_Ptvseta 'Charge MisID Rate in (p_{T}-#eta) plane' num_chargemisid_pTvseta num_reco_pTvseta",
    "chargeMisIdRate_hit_TG 'Charge MisID Rate (TG) vs hit' TG_num_chargemisid_hit TG_num_reco_hit",
    "chargeMisIdRate_layer_TG 'Charge MisID Rate (TG) vs layer' TG_num_chargemisid_hit TG_num_reco_layer",
    "chargeMisIdRate_pixellayer_TG 'Charge MisID Rate (TG) vs pixel layer' TG_num_chargemisid_hit TG_num_reco_pixellayer",
    "chargeMisIdRate_3Dlayer_TG 'Charge MisID Rate (TG) vs 3Dlayer' TG_num_chargemisid_hit TG_num_reco_3Dlayer",
    "chargeMisIdRate_pu_TG 'Charge MisID Rate (TG) vs pu' TG_num_chargemisid_pu TG_num_reco_pu",
    "chargeMisIdRate_phi_TG 'Charge MisID Rate (TG) vs #phi' TG_num_chargemisid_phi TG_num_reco_phi",
    "chargeMisIdRate_dxy_TG 'Charge MisID Rate (TG) vs Dxy' TG_num_chargemisid_dxy TG_num_reco_dxy",
    "chargeMisIdRate_dz_TG 'Charge MisID Rate (TG) vs Dz' TG_num_chargemisid_versus_dz TG_num_reco_dz",
    "chargeMisIdRate_dxypv_TG 'Charge MisID Rate (TG) vs Dxy(PV)' TG_num_chargemisid_dxypv TG_num_reco_dxypv",
    "chargeMisIdRate_dzpv_TG 'Charge MisID Rate (TG) vs Dz(PV)' TG_num_chargemisid_versus_dzpv TG_num_reco_dzpv",
    "chargeMisIdRate_dxypv_zoomed_TG 'Charge MisID Rate (TG) vs Dxy(PV)' TG_num_chargemisid_dxypv_zoomed TG_num_reco_dxypv_zoomed",
    "chargeMisIdRate_dzpv_zoomed_TG 'Charge MisID Rate (TG) vs Dz(PV)' TG_num_chargemisid_versus_dzpv_zoomed TG_num_reco_dzpv_zoomed",
    "chargeMisIdRate_chi2_TG 'Charge MisID Rate (TG) vs normalized #chi^{2}' TG_num_chargemisid_chi2 TG_num_reco_chi2",
    "effic_vs_vertpos_TG 'Efficiency (TG) vs vertpos' TG_num_assoc(simToReco)_vertpos TG_num_simul_vertpos",
    "effic_vs_zpos_TG 'Efficiency (TG) vs zpos' TG_num_assoc(simToReco)_zpos TG_num_simul_zpos",
    "effic_vs_dr_TG 'Efficiency (TG) vs dr' TG_num_assoc(simToReco)_dr TG_num_simul_dr",
    "effic_vs_drj_TG 'Efficiency (TG) vs dr (track,jet)' TG_num_assoc(simToReco)_drj TG_num_simul_drj",




    "effic_vertcount_barrel 'efficiency in barrel vs N of pileup vertices' num_assoc(simToReco)_vertcount_barrel num_simul_vertcount_barrel",
    "effic_vertcount_fwdpos 'efficiency in endcap(+) vs N of pileup vertices' num_assoc(simToReco)_vertcount_fwdpos num_simul_vertcount_fwdpos",
    "effic_vertcount_fwdneg 'efficiency in endcap(-) vs N of pileup vertices' num_assoc(simToReco)_vertcount_fwdneg num_simul_vertcount_fwdneg",
    "effic_vertz_barrel 'efficiency in barrel vs z of primary interaction vertex' num_assoc(simToReco)_vertz_barrel num_simul_vertz_barrel",
    "effic_vertz_fwdpos 'efficiency in endcap(+) vs z of primary interaction vertex' num_assoc(simToReco)_vertz_fwdpos num_simul_vertz_fwdpos",
    "effic_vertz_fwdneg 'efficiency in endcap(-) vs z of primary interaction vertex' num_assoc(simToReco)_vertz_fwdneg num_simul_vertz_fwdneg",
    "pileuprate_eta 'Pileup Rate vs #eta' num_pileup_eta num_reco_eta",
    "pileuprate_pt 'Pileup rate vs p_{T}' num_pileup_pT num_reco_pT",
#    "pileuprate_Ptvseta 'Pileup rate in (p_{T}-#eta) plane' num_pileup_pTvseta num_reco_pTvseta",
    "pileuprate_hit 'Pileup rate vs hit' num_pileup_hit num_reco_hit",
    "pileuprate_layer 'Pileup rate vs layer' num_pileup_layer num_reco_layer",
    "pileuprate_pixellayer 'Pileup rate vs layer' num_pileup_pixellayer num_reco_pixellayer",
    "pileuprate_3Dlayer 'Pileup rate vs 3D layer' num_pileup_3Dlayer num_reco_3Dlayer",
    "pileuprate_pu 'Pileup rate vs pu' num_pileup_pu num_reco_pu",
    "pileuprate_phi 'Pileup rate vs #phi' num_pileup_phi num_reco_phi",
    "pileuprate_dxy 'Pileup rate vs dxy' num_pileup_dxy num_reco_dxy",
    "pileuprate_dz 'Pileup rate vs dz' num_pileup_dz num_reco_dz",
    "pileuprate_dxypv 'Pileup rate vs dxy(PV)' num_pileup_dxypv num_reco_dxypv",
    "pileuprate_dzpv 'Pileup rate vs dz(PV)' num_pileup_dzpv num_reco_dzpv",
    "pileuprate_dxypv_zoomed 'Pileup rate vs dxy(PV)' num_pileup_dxypv_zoomed num_reco_dxypv_zoomed",
    "pileuprate_dzpv_zoomed 'Pileup rate vs dz(PV)' num_pileup_dzpv_zoomed num_reco_dzpv_zoomed",
    "pileuprate_vertpos 'Pileup rate vs vertpos' num_pileup_vertpos num_reco_vertpos",
    "pileuprate_zpos 'Pileup rate vs zpos' num_pileup_zpos num_reco_zpos",
    "pileuprate_dr 'Pileup rate vs dr' num_pileup_dr num_reco_dr",
    "pileuprate_drj 'Pileup rate vs dr (track,jet)' num_pileup_drj num_reco_drj",
    "pileuprate_chi2 'Pileup rate vs normalized #chi^{2}' num_pileup_chi2 num_reco_chi2",
    "pileuprate_seedingLayerSet 'Pileup rate vs. seedingLayerSet' num_pileup_seedingLayerSet num_reco_seedingLayerSet",
    "fakerate_vs_eta 'Fake rate vs #eta' num_assoc(recoToSim)_eta num_reco_eta fake",
    "fakerate_vs_pt 'Fake rate vs p_{T}' num_assoc(recoToSim)_pT num_reco_pT fake",
#    "fakeratePtvseta 'Fake rate in (p_{T}-#eta) plane' num_assoc(recoToSim)_pTvseta num_reco_pTvseta fake",
    "fakerate_vs_hit 'Fake rate vs hit' num_assoc(recoToSim)_hit num_reco_hit fake",
    "fakerate_vs_layer 'Fake rate vs layer' num_assoc(recoToSim)_layer num_reco_layer fake",
    "fakerate_vs_pixellayer 'Fake rate vs layer' num_assoc(recoToSim)_pixellayer num_reco_pixellayer fake",
    "fakerate_vs_3Dlayer 'Fake rate vs 3D layer' num_assoc(recoToSim)_3Dlayer num_reco_3Dlayer fake",
    "fakerate_vs_pu 'Fake rate vs pu' num_assoc(recoToSim)_pu num_reco_pu fake",
    "fakerate_vs_phi 'Fake rate vs phi' num_assoc(recoToSim)_phi num_reco_phi fake",
    "fakerate_vs_dxy 'Fake rate vs dxy' num_assoc(recoToSim)_dxy num_reco_dxy fake",
    "fakerate_vs_dz 'Fake rate vs dz' num_assoc(recoToSim)_dz num_reco_dz fake",
    "fakerate_vs_dxypv 'Fake rate vs dxypv' num_assoc(recoToSim)_dxypv num_reco_dxypv fake",
    "fakerate_vs_dzpv 'Fake rate vs dzpv' num_assoc(recoToSim)_dzpv num_reco_dzpv fake",
    "fakerate_vs_dxypv_zoomed 'Fake rate vs dxypv' num_assoc(recoToSim)_dxypv_zoomed num_reco_dxypv_zoomed fake",
    "fakerate_vs_dzpv_zoomed 'Fake rate vs dzpv' num_assoc(recoToSim)_dzpv_zoomed num_reco_dzpv_zoomed fake",
    "fakerate_vs_vertpos 'Fake rate vs vertpos' num_assoc(recoToSim)_vertpos num_reco_vertpos fake",
    "fakerate_vs_zpos 'Fake rate vs vertpos' num_assoc(recoToSim)_zpos num_reco_zpos fake",
    "fakerate_vs_dr 'Fake rate vs dr' num_assoc(recoToSim)_dr num_reco_dr fake",
    "fakerate_vs_drj 'Fake rate vs dr (track,jet)' num_assoc(recoToSim)_drj num_reco_drj fake",
    "fakerate_vs_chi2 'Fake rate vs normalized #chi^{2}' num_assoc(recoToSim)_chi2 num_reco_chi2 fake",
    "fakerate_vs_seedingLayerSet 'Fake rate vs. seedingLayerSet' num_assoc(recoToSim)_seedingLayerSet num_reco_seedingLayerSet fake",
    "fakerate_vertcount_barrel 'fake rate in barrel vs N of pileup vertices' num_assoc(recoToSim)_vertcount_barrel num_reco_vertcount_barrel fake",
    "fakerate_vertcount_fwdpos 'fake rate in endcap(+) vs N of pileup vertices' num_assoc(recoToSim)_vertcount_fwdpos num_reco_vertcount_fwdpos fake",
    "fakerate_vertcount_fwdneg 'fake rate in endcap(-) vs N of pileup vertices' num_assoc(recoToSim)_vertcount_fwdneg num_reco_vertcount_fwdneg fake",
    "fakerate_ootpu_entire 'fake rate from out of time pileup vs N of pileup vertices' num_assoc(recoToSim)_ootpu_entire num_reco_ootpu_entire fake",
    "fakerate_ootpu_barrel 'fake rate from out of time pileup in barrel vs N of pileup vertices' num_assoc(recoToSim)_ootpu_barrel num_reco_ootpu_barrel fake",
    "fakerate_ootpu_fwdpos 'fake rate from out of time pileup in endcap(+) vs N of pileup vertices' num_assoc(recoToSim)_ootpu_fwdpos num_reco_ootpu_fwdpos fake",
    "fakerate_ootpu_fwdneg 'fake rate from out of time pileup in endcap(-) vs N of pileup vertices' num_assoc(recoToSim)_ootpu_fwdneg num_reco_ootpu_fwdneg fake",



    "effic_vertcount_barrel_TG 'efficiency (TG) in barrel vs N of pileup vertices' TG_num_assoc(simToReco)_vertcount_barrel TG_num_simul_vertcount_barrel",
    "effic_vertcount_fwdpos_TG 'efficiency (TG) in endcap(+) vs N of pileup vertices' TG_num_assoc(simToReco)_vertcount_fwdpos TG_num_simul_vertcount_fwdpos",
    "effic_vertcount_fwdneg_TG 'efficiency (TG) in endcap(-) vs N of pileup vertices' TG_num_assoc(simToReco)_vertcount_fwdneg TG_num_simul_vertcount_fwdneg",
    "effic_vertz_barrel_TG 'efficiency (TG) in barrel vs z of primary interaction vertex' TG_num_assoc(simToReco)_vertz_barrel TG_num_simul_vertz_barrel",
    "effic_vertz_fwdpos_TG 'efficiency (TG) in endcap(+) vs z of primary interaction vertex' TG_num_assoc(simToReco)_vertz_fwdpos TG_num_simul_vertz_fwdpos",
    "effic_vertz_fwdneg_TG 'efficiency (TG) in endcap(-) vs z of primary interaction vertex' TG_num_assoc(simToReco)_vertz_fwdneg TG_num_simul_vertz_fwdneg",
    "pileuprate_eta_TG 'Pileup Rate (TG) vs #eta' TG_num_pileup_eta TG_num_reco_eta",
    "pileuprate_pt_TG 'Pileup (TG) rate vs p_{T}' TG_num_pileup_pT TG_num_reco_pT",
#    "pileuprate_Ptvseta 'Pileup (TG) rate in (p_{T}-#eta) plane' num_pileup_pTvseta num_reco_pTvseta",
    "pileuprate_hit_TG 'Pileup (TG) rate vs hit' TG_num_pileup_hit TG_num_reco_hit",
    "pileuprate_layer_TG 'Pileup (TG) rate vs layer' TG_num_pileup_layer TG_num_reco_layer",
    "pileuprate_pixellayer_TG 'Pileup (TG) rate vs layer' TG_num_pileup_pixellayer TG_num_reco_pixellayer",
    "pileuprate_3Dlayer_TG 'Pileup (TG) rate vs 3D layer' TG_num_pileup_3Dlayer TG_num_reco_3Dlayer",
    "pileuprate_pu_TG 'Pileup (TG) rate vs pu' TG_num_pileup_pu TG_num_reco_pu",
    "pileuprate_phi_TG 'Pileup (TG) rate vs #phi' TG_num_pileup_phi TG_num_reco_phi",
    "pileuprate_dxy_TG 'Pileup (TG) rate vs dxy' TG_num_pileup_dxy TG_num_reco_dxy",
    "pileuprate_dz_TG 'Pileup (TG) rate vs dz' TG_num_pileup_dz TG_num_reco_dz",
    "pileuprate_dxypv_TG 'Pileup (TG) rate vs dxy(PV)' TG_num_pileup_dxypv TG_num_reco_dxypv",
    "pileuprate_dzpv_TG 'Pileup (TG) rate vs dz(PV)' TG_num_pileup_dzpv TG_num_reco_dzpv",
    "pileuprate_dxypv_zoomed_TG 'Pileup (TG) rate vs dxy(PV)' TG_num_pileup_dxypv_zoomed TG_num_reco_dxypv_zoomed",
    "pileuprate_dzpv_zoomed_TG 'Pileup (TG) rate vs dz(PV)' TG_num_pileup_dzpv_zoomed TG_num_reco_dzpv_zoomed",
    "pileuprate_vertpos_TG 'Pileup (TG) rate vs vertpos' TG_num_pileup_vertpos TG_num_reco_vertpos",
    "pileuprate_zpos_TG 'Pileup (TG) rate vs zpos' TG_num_pileup_zpos TG_num_reco_zpos",
    "pileuprate_dr_TG 'Pileup (TG) rate vs dr' TG_num_pileup_dr TG_num_reco_dr",
    "pileuprate_drj_TG 'Pileup (TG) rate vs dr (track,jet)' TG_num_pileup_drj TG_num_reco_drj",
    "pileuprate_chi2_TG 'Pileup (TG) rate vs normalized #chi^{2}' TG_num_pileup_chi2 TG_num_reco_chi2",
    "pileuprate_seedingLayerSet_TG 'Pileup (TG) rate vs. seedingLayerSet' TG_num_pileup_seedingLayerSet TG_num_reco_seedingLayerSet",
    "fakerate_vs_eta_TG 'Fake (TG) rate vs #eta' TG_num_assoc(recoToSim)_eta TG_num_reco_eta fake",
    "fakerate_vs_pt_TG 'Fake (TG) rate vs p_{T}' TG_num_assoc(recoToSim)_pT TG_num_reco_pT fake",
#    "fakeratePtvseta 'Fake (TG) rate in (p_{T}-#eta) plane' num_assoc(recoToSim)_pTvseta num_reco_pTvseta fake",
    "fakerate_vs_hit_TG 'Fake (TG) rate vs hit' TG_num_assoc(recoToSim)_hit TG_num_reco_hit fake",
    "fakerate_vs_layer_TG 'Fake (TG) rate vs layer' TG_num_assoc(recoToSim)_layer TG_num_reco_layer fake",
    "fakerate_vs_pixellayer_TG 'Fake (TG) rate vs layer' TG_num_assoc(recoToSim)_pixellayer TG_num_reco_pixellayer fake",
    "fakerate_vs_3Dlayer_TG 'Fake (TG) rate vs 3D layer' TG_num_assoc(recoToSim)_3Dlayer TG_num_reco_3Dlayer fake",
    "fakerate_vs_pu_TG 'Fake (TG) rate vs pu' TG_num_assoc(recoToSim)_pu TG_num_reco_pu fake",
    "fakerate_vs_phi_TG 'Fake (TG) rate vs phi' TG_num_assoc(recoToSim)_phi TG_num_reco_phi fake",
    "fakerate_vs_dxy_TG 'Fake (TG) rate vs dxy' TG_num_assoc(recoToSim)_dxy TG_num_reco_dxy fake",
    "fakerate_vs_dz_TG 'Fake (TG) rate vs dz' TG_num_assoc(recoToSim)_dz TG_num_reco_dz fake",
    "fakerate_vs_dxypv_TG 'Fake (TG) rate vs dxypv' TG_num_assoc(recoToSim)_dxypv TG_num_reco_dxypv fake",
    "fakerate_vs_dzpv_TG 'Fake (TG) rate vs dzpv' TG_num_assoc(recoToSim)_dzpv TG_num_reco_dzpv fake",
    "fakerate_vs_dxypv_zoomed_TG 'Fake (TG) rate vs dxypv' TG_num_assoc(recoToSim)_dxypv_zoomed TG_num_reco_dxypv_zoomed fake",
    "fakerate_vs_dzpv_zoomed_TG 'Fake (TG) rate vs dzpv' TG_num_assoc(recoToSim)_dzpv_zoomed TG_num_reco_dzpv_zoomed fake",
    "fakerate_vs_vertpos_TG 'Fake (TG) rate vs vertpos' TG_num_assoc(recoToSim)_vertpos TG_num_reco_vertpos fake",
    "fakerate_vs_zpos_TG 'Fake (TG) rate vs vertpos' TG_num_assoc(recoToSim)_zpos TG_num_reco_zpos fake",
    "fakerate_vs_dr_TG 'Fake (TG) rate vs dr' TG_num_assoc(recoToSim)_dr TG_num_reco_dr fake",
    "fakerate_vs_drj_TG 'Fake (TG) rate vs dr (track,jet)' TG_num_assoc(recoToSim)_drj TG_num_reco_drj fake",
    "fakerate_vs_chi2_TG 'Fake (TG) rate vs normalized #chi^{2}' TG_num_assoc(recoToSim)_chi2 TG_num_reco_chi2 fake",
    "fakerate_vs_seedingLayerSet_TG 'Fake (TG) rate vs. seedingLayerSet' TG_num_assoc(recoToSim)_seedingLayerSet TG_num_reco_seedingLayerSet fake",
    "fakerate_vertcount_barrel_TG 'Fake (TG) rate in barrel vs N of pileup vertices' TG_num_assoc(recoToSim)_vertcount_barrel TG_num_reco_vertcount_barrel fake",
    "fakerate_vertcount_fwdpos_TG 'Fake (TG) rate in endcap(+) vs N of pileup vertices' TG_num_assoc(recoToSim)_vertcount_fwdpos TG_num_reco_vertcount_fwdpos fake",
    "fakerate_vertcount_fwdneg_TG 'Fake (TG) rate in endcap(-) vs N of pileup vertices' TG_num_assoc(recoToSim)_vertcount_fwdneg TG_num_reco_vertcount_fwdneg fake",
    "fakerate_ootpu_entire_TG 'Fake (TG) rate from out of time pileup vs N of pileup vertices' TG_num_assoc(recoToSim)_ootpu_entire TG_num_reco_ootpu_entire fake",
    "fakerate_ootpu_barrel_TG 'Fake (TG) rate from out of time pileup in barrel vs N of pileup vertices' TG_num_assoc(recoToSim)_ootpu_barrel TG_num_reco_ootpu_barrel fake",
    "fakerate_ootpu_fwdpos_TG 'Fake (TG) rate from out of time pileup in endcap(+) vs N of pileup vertices' TG_num_assoc(recoToSim)_ootpu_fwdpos TG_num_reco_ootpu_fwdpos fake",
    "fakerate_ootpu_fwdneg_TG 'Fake (TG) rate from out of time pileup in endcap(-) vs N of pileup vertices' TG_num_assoc(recoToSim)_ootpu_fwdneg TG_num_reco_ootpu_fwdneg fake",





    "effic_vs_dzpvcut 'Efficiency vs. dz (PV)' num_assoc(simToReco)_dzpvcut num_simul_dzpvcut",
    "effic_vs_dzpvcut2 'Efficiency (tracking eff factorized out) vs. dz (PV)' num_assoc(simToReco)_dzpvcut num_simul2_dzpvcut",
    "effic_vs_dzpvsigcut 'Efficiency vs. dz(PV)/dzError' num_assoc(simToReco)_dzpvsigcut num_simul_dzpvsigcut",
    "effic_vs_dzpvsigcut2 'Efficiency (tracking eff factorized out) vs. dz(PV)/dzError' num_assoc(simToReco)_dzpvsigcut num_simul2_dzpvsigcut",
    "effic_vs_simpvz 'Efficiency vs. sim PV z' num_assoc(simToReco)_simpvz num_simul_simpvz",
    "effic_vs_mva1cut 'Efficiency (tracking eff factorized out) vs. MVA1' num_assoc(simToReco)_mva1cut num_simul2_mva1cut",
    "effic_vs_mva2cut 'Efficiency (tracking eff factorized out) vs. MVA2' num_assoc(simToReco)_mva2cut num_simul2_mva2cut",
    "effic_vs_mva2cut_hp 'Efficiency (tracking eff factorized out) vs. MVA2' num_assoc(simToReco)_mva2cut_hp num_simul2_mva2cut_hp",
    "effic_vs_mva3cut 'Efficiency (tracking eff factorized out) vs. MVA3' num_assoc(simToReco)_mva3cut num_simul2_mva3cut",
    "effic_vs_mva3cut_hp 'Efficiency (tracking eff factorized out) vs. MVA3' num_assoc(simToReco)_mva3cut_hp num_simul2_mva3cut_hp",

    "pileuprate_dzpvcut 'Pileup rate vs. dz(PV)' num_pileup_dzpvcut num_reco_dzpvcut",
    "pileuprate_dzpvsigcut 'Pileup rate vs. dz(PV)/dzError' num_pileup_dzpvsigcut num_reco_dzpvsigcut",
    "pileuprate_simpvz 'Pileup rate vs. sim PV z' num_pileup_simpvz num_reco_simpvz",

    "fakerate_vs_dzpvcut 'Fake rate vs. dz(PV)' num_assoc(recoToSim)_dzpvcut num_reco_dzpvcut fake",
    "fakerate_vs_dzpvsigcut 'Fake rate vs. dz(PV)/dzError' num_assoc(recoToSim)_dzpvsigcut num_reco_dzpvsigcut fake",
    "fakerate_vs_simpvz 'Fake rate vs. sim PV z' num_assoc(recoToSim)_simpvz num_reco_simpvz fake",
    "fakerate_vs_mva1 'Fake rate vs. MVA1' num_assoc(recoToSim)_mva1 num_reco_mva1 fake",
    "fakerate_vs_mva2 'Fake rate vs. MVA2' num_assoc(recoToSim)_mva2 num_reco_mva2 fake",
    "fakerate_vs_mva3 'Fake rate vs. MVA3' num_assoc(recoToSim)_mva3 num_reco_mva3 fake",
    "fakerate_vs_mva1cut 'Fake rate vs. MVA1' num_assoc(recoToSim)_mva1cut num_reco_mva1cut fake",
    "fakerate_vs_mva2cut 'Fake rate vs. MVA2' num_assoc(recoToSim)_mva2cut num_reco_mva2cut fake",
    "fakerate_vs_mva2cut_hp 'Fake rate vs. MVA2' num_assoc(recoToSim)_mva2cut_hp num_reco_mva2cut_hp fake",
    "fakerate_vs_mva3cut 'Fake rate vs. MVA3' num_assoc(recoToSim)_mva3cut num_reco_mva3cut fake",
    "fakerate_vs_mva3cut_hp 'Fake rate vs. MVA3' num_assoc(recoToSim)_mva3cut_hp num_reco_mva3cut_hp fake",

    "duplicatesRate_simpvz 'Duplicates Rate vs sim PV z' num_duplicate_simpvz num_reco_simpvz",




    "effic_vs_dzpvcut_TG 'Efficiency (TG) vs. dz (PV)' TG_num_assoc(simToReco)_dzpvcut TG_num_simul_dzpvcut",
    "effic_vs_dzpvcut2_TG 'Efficiency (TG) (tracking eff factorized out) vs. dz (PV)' TG_num_assoc(simToReco)_dzpvcut TG_num_simul2_dzpvcut",
    "effic_vs_dzpvsigcut_TG 'Efficiency (TG) vs. dz(PV)/dzError' TG_num_assoc(simToReco)_dzpvsigcut TG_num_simul_dzpvsigcut",
    "effic_vs_dzpvsigcut2_TG 'Efficiency (TG) (tracking eff factorized out) vs. dz(PV)/dzError' TG_num_assoc(simToReco)_dzpvsigcut TG_num_simul2_dzpvsigcut",
    "effic_vs_simpvz_TG 'Efficiency (TG) vs. sim PV z' TG_num_assoc(simToReco)_simpvz TG_num_simul_simpvz",
    "effic_vs_mva1cut_TG 'Efficiency (TG) (tracking eff factorized out) vs. MVA1' TG_num_assoc(simToReco)_mva1cut TG_num_simul2_mva1cut",
    "effic_vs_mva2cut_TG 'Efficiency (TG) (tracking eff factorized out) vs. MVA2' TG_num_assoc(simToReco)_mva2cut TG_num_simul2_mva2cut",
    "effic_vs_mva2cut_hp_TG 'Efficiency (TG) (tracking eff factorized out) vs. MVA2' TG_num_assoc(simToReco)_mva2cut_hp TG_num_simul2_mva2cut_hp",
    "effic_vs_mva3cut_TG 'Efficiency (TG) (tracking eff factorized out) vs. MVA3' TG_num_assoc(simToReco)_mva3cut TG_num_simul2_mva3cut",
    "effic_vs_mva3cut_hp_TG 'Efficiency (TG) (tracking eff factorized out) vs. MVA3' TG_num_assoc(simToReco)_mva3cut_hp TG_num_simul2_mva3cut_hp",

    "pileuprate_dzpvcut_TG 'Pileup rate (TG) vs. dz(PV)' TG_num_pileup_dzpvcut TG_num_reco_dzpvcut",
    "pileuprate_dzpvsigcut_TG 'Pileup rate (TG) vs. dz(PV)/dzError' TG_num_pileup_dzpvsigcut TG_num_reco_dzpvsigcut",
    "pileuprate_simpvz_TG 'Pileup rate (TG) vs. sim PV z' TG_num_pileup_simpvz TG_num_reco_simpvz",

    "fakerate_vs_dzpvcut_TG 'Fake rate (TG) vs. dz(PV)' TG_num_assoc(recoToSim)_dzpvcut TG_num_reco_dzpvcut fake",
    "fakerate_vs_dzpvsigcut_TG 'Fake rate (TG) vs. dz(PV)/dzError' TG_num_assoc(recoToSim)_dzpvsigcut TG_num_reco_dzpvsigcut fake",
    "fakerate_vs_simpvz_TG 'Fake rate (TG) vs. sim PV z' TG_num_assoc(recoToSim)_simpvz TG_num_reco_simpvz fake",
    "fakerate_vs_mva1_TG 'Fake rate (TG) vs. MVA1' TG_num_assoc(recoToSim)_mva1 TG_num_reco_mva1 fake",
    "fakerate_vs_mva2_TG 'Fake rate (TG) vs. MVA2' TG_num_assoc(recoToSim)_mva2 TG_num_reco_mva2 fake",
    "fakerate_vs_mva3_TG 'Fake rate (TG) vs. MVA3' TG_num_assoc(recoToSim)_mva3 TG_num_reco_mva3 fake",
    "fakerate_vs_mva1cut_TG 'Fake rate (TG) vs. MVA1' TG_num_assoc(recoToSim)_mva1cut TG_num_reco_mva1cut fake",
    "fakerate_vs_mva2cut_TG 'Fake rate (TG) vs. MVA2' TG_num_assoc(recoToSim)_mva2cut TG_num_reco_mva2cut fake",
    "fakerate_vs_mva2cut_hp_TG 'Fake rate (TG) vs. MVA2' TG_num_assoc(recoToSim)_mva2cut_hp TG_num_reco_mva2cut_hp fake",
    "fakerate_vs_mva3cut_TG 'Fake rate (TG) vs. MVA3' TG_num_assoc(recoToSim)_mva3cut TG_num_reco_mva3cut fake",
    "fakerate_vs_mva3cut_hp_TG 'Fake rate (TG) vs. MVA3' TG_num_assoc(recoToSim)_mva3cut_hp TG_num_reco_mva3cut_hp fake",

    "duplicatesRate_simpvz_TG 'Duplicates Rate (TG) vs sim PV z' nTG_um_duplicate_simpvz TG_num_reco_simpvz",



    ),
    resolution = cms.vstring(
                             "cotThetares_vs_eta '#sigma(cot(#theta)) vs #eta' cotThetares_vs_eta",
                             "cotThetares_vs_pt '#sigma(cot(#theta)) vs p_{T}' cotThetares_vs_pt",
                             "h_dxypulleta 'd_{xy} Pull vs #eta' dxypull_vs_eta",
                             "h_dxypullpt 'd_{xy} Pull vs p_{T}' dxypull_vs_pt",
                             "dxyres_vs_eta '#sigma(d_{xy}) vs #eta' dxyres_vs_eta",
                             "dxyres_vs_phi '#sigma(d_{xy}) vs #phi' dxyres_vs_phi",
                             "dxyres_vs_pt '#sigma(d_{xy}) vs p_{T}' dxyres_vs_pt",
                             "h_dzpulleta 'd_{z} Pull vs #eta' dzpull_vs_eta",
                             "h_dzpullpt 'd_{z} Pull vs p_{T}' dzpull_vs_pt",
                             "dzres_vs_eta '#sigma(d_{z}) vs #eta' dzres_vs_eta",
                             "dzres_vs_phi '#sigma(d_{z}) vs #phi' dzres_vs_phi",
                             "dzres_vs_pt '#sigma(d_{z}) vs p_{T}' dzres_vs_pt",
                             "etares_vs_eta '#sigma(#eta) vs #eta' etares_vs_eta",
                             "h_phipulleta '#phi Pull vs #eta' phipull_vs_eta",
                             "h_phipullpt '#phi Pull vs p_{T}' phipull_vs_pt",
                             "h_phipullphi '#phi Pull vs #phi' phipull_vs_phi",
                             "phires_vs_eta '#sigma(#phi) vs #eta' phires_vs_eta",
                             "phires_vs_phi '#sigma(#phi) vs #phi' phires_vs_phi",
                             "phires_vs_pt '#sigma(#phi) vs p_{T}' phires_vs_pt",
                             "h_ptpulleta 'p_{T} Pull vs #eta' ptpull_vs_eta",
                             "h_ptpullpt 'p_{T} Pull vs p_{T}' ptpull_vs_pt",
                             "h_ptpullphi 'p_{T} Pull vs #phi' ptpull_vs_phi",
                             "ptres_vs_eta '#sigma(p_{T}) vs #eta' ptres_vs_eta",
                             "ptres_vs_phi '#sigma(p_{T}) vs #phi' ptres_vs_phi",
                             "ptres_vs_pt '#sigma(p_{T}) vs p_{T}' ptres_vs_pt",
                             "h_thetapulleta '#theta Pull vs #eta' thetapull_vs_eta",
                             "h_thetapullpt '#theta Pull vs p_{T}' thetapull_vs_pt",
                             "h_thetapullphi '#theta Pull vs #phi' thetapull_vs_phi"

                             "TG_cotThetares_vs_eta '(TG) #sigma(cot(#theta)) vs #eta' TG_cotThetares_vs_eta",
                             "TG_cotThetares_vs_pt '(TG) #sigma(cot(#theta)) vs p_{T}' TG_cotThetares_vs_pt",
                             "h_TG_dxypulleta '(TG) d_{xy} Pull vs #eta' TG_dxypull_vs_eta",
                             "h_TG_dxypullpt '(TG) d_{xy} Pull vs p_{T}' TG_dxypull_vs_pt",
                             "TG_dxyres_vs_eta '(TG) #sigma(d_{xy}) vs #eta' TG_dxyres_vs_eta",
                             "TG_dxyres_vs_phi '(TG) #sigma(d_{xy}) vs #phi' TG_dxyres_vs_phi",
                             "TG_dxyres_vs_pt '(TG) #sigma(d_{xy}) vs p_{T}' TG_dxyres_vs_pt",
                             "h_TG_dzpulleta '(TG) d_{z} Pull vs #eta' TG_dzpull_vs_eta",
                             "h_TG_dzpullpt '(TG) d_{z} Pull vs p_{T}' TG_dzpull_vs_pt",
                             "TG_dzres_vs_eta '(TG) #sigma(d_{z}) vs #eta' TG_dzres_vs_eta",
                             "TG_dzres_vs_phi '(TG) #sigma(d_{z}) vs #phi' TG_dzres_vs_phi",
                             "TG_dzres_vs_pt '(TG) #sigma(d_{z}) vs p_{T}' TG_dzres_vs_pt",
                             "TG_etares_vs_eta '(TG) #sigma(#eta) vs #eta' TG_etares_vs_eta",
                             "h_TG_phipulleta '(TG) #phi Pull vs #eta' TG_phipull_vs_eta",
                             "h_TG_phipullpt '(TG) #phi Pull vs p_{T}' TG_phipull_vs_pt",
                             "h_TG_phipullphi '(TG) #phi Pull vs #phi' TG_phipull_vs_phi",
                             "TG_phires_vs_eta '(TG) #sigma(#phi) vs #eta' TG_phires_vs_eta",
                             "TG_phires_vs_phi '(TG) #sigma(#phi) vs #phi' TG_phires_vs_phi",
                             "TG_phires_vs_pt '(TG) #sigma(#phi) vs p_{T}' TG_phires_vs_pt",
                             "h_TG_ptpulleta '(TG) p_{T} Pull vs #eta' TG_ptpull_vs_eta",
                             "h_TG_ptpullpt '(TG) p_{T} Pull vs p_{T}' TG_ptpull_vs_pt",
                             "h_TG_ptpullphi '(TG) p_{T} Pull vs #phi' TG_ptpull_vs_phi",
                             "TG_ptres_vs_eta '(TG) #sigma(p_{T}) vs #eta' TG_ptres_vs_eta",
                             "TG_ptres_vs_phi '(TG) #sigma(p_{T}) vs #phi' TG_ptres_vs_phi",
                             "TG_ptres_vs_pt '(TG) #sigma(p_{T}) vs p_{T}' TG_ptres_vs_pt",
                             "h_TG_thetapulleta '(TG) #theta Pull vs #eta' TG_thetapull_vs_eta",
                             "h_TG_thetapullpt '(TG) #theta Pull vs p_{T}' TG_thetapull_vs_pt",
                             "h_TG_thetapullphi '(TG) #theta Pull vs #phi' TG_thetapull_vs_phi"
                             ),
    cumulativeDists = cms.untracked.vstring(
        "num_reco_dzpvcut",
        "num_assoc(recoToSim)_dzpvcut",
        "num_assoc(simToReco)_dzpvcut",
        "num_simul_dzpvcut",
        "num_simul2_dzpvcut",
        "num_pileup_dzpvcut",
        "num_reco_dzpvsigcut",
        "num_assoc(recoToSim)_dzpvsigcut",
        "num_assoc(simToReco)_dzpvsigcut",
        "num_simul_dzpvsigcut",
        "num_simul2_dzpvsigcut",
        "num_pileup_dzpvsigcut",
        "num_reco_mva1cut descending",
        "num_reco_mva2cut descending",
        "num_reco_mva2cut_hp descending",
        "num_reco_mva3cut descending",
        "num_reco_mva3cut_hp descending",
        "num_assoc(recoToSim)_mva1cut descending",
        "num_assoc(recoToSim)_mva2cut descending",
        "num_assoc(recoToSim)_mva2cut_hp descending",
        "num_assoc(recoToSim)_mva3cut descending",
        "num_assoc(recoToSim)_mva3cut_hp descending",
        "num_assoc(simToReco)_mva1cut descending",
        "num_assoc(simToReco)_mva2cut descending",
        "num_assoc(simToReco)_mva2cut_hp descending",
        "num_assoc(simToReco)_mva3cut descending",
        "num_assoc(simToReco)_mva3cut_hp descending",
        "num_simul2_mva1cut descending",
        "num_simul2_mva2cut descending",
        "num_simul2_mva2cut_hp descending",
        "num_simul2_mva3cut descending",
        "num_simul2_mva3cut_hp descending",

        "TG_num_reco_dzpvcut",
        "TG_num_assoc(recoToSim)_dzpvcut",
        "TG_num_assoc(simToReco)_dzpvcut",
        "TG_num_simul_dzpvcut",
        "TG_num_simul2_dzpvcut",
        "TG_num_pileup_dzpvcut",
        "TG_num_reco_dzpvsigcut",
        "TG_num_assoc(recoToSim)_dzpvsigcut",
        "TG_num_assoc(simToReco)_dzpvsigcut",
        "TG_num_simul_dzpvsigcut",
        "TG_num_simul2_dzpvsigcut",
        "TG_num_pileup_dzpvsigcut",
        "TG_num_reco_mva1cut descending",
        "TG_num_reco_mva2cut descending",
        "TG_num_reco_mva2cut_hp descending",
        "TG_num_reco_mva3cut descending",
        "TG_num_reco_mva3cut_hp descending",
        "TG_num_assoc(recoToSim)_mva1cut descending",
        "TG_num_assoc(recoToSim)_mva2cut descending",
        "TG_num_assoc(recoToSim)_mva2cut_hp descending",
        "TG_num_assoc(recoToSim)_mva3cut descending",
        "TG_num_assoc(recoToSim)_mva3cut_hp descending",
        "TG_num_assoc(simToReco)_mva1cut descending",
        "TG_num_assoc(simToReco)_mva2cut descending",
        "TG_num_assoc(simToReco)_mva2cut_hp descending",
        "TG_num_assoc(simToReco)_mva3cut descending",
        "TG_num_assoc(simToReco)_mva3cut_hp descending",
        "TG_num_simul2_mva1cut descending",
        "TG_num_simul2_mva2cut descending",
        "TG_num_simul2_mva2cut_hp descending",
        "TG_num_simul2_mva3cut descending",
        "TG_num_simul2_mva3cut_hp descending",

    ),
    noFlowDists = cms.untracked.vstring(),
    outputFileName = cms.untracked.string("")
)

_addNoFlow(postProcessorTrack)

postProcessorTrack2D = DQMEDHarvester("DQMGenericClient",
    makeGlobalEffienciesPlot = cms.untracked.bool(False),
    subDirs = cms.untracked.vstring(_defaultSubdirs),
    efficiency = cms.vstring(
    "efficPtvseta 'Efficiency in p_{T}-#eta plane' num_assoc(simToReco)_pTvseta num_simul_pTvseta",
    "duplicatesRate_Ptvseta 'Duplicates Rate in (p_{T}-#eta) plane' num_duplicate_pTvseta num_reco_pTvseta",
    "chargeMisIdRate_Ptvseta 'Charge MisID Rate in (p_{T}-#eta) plane' num_chargemisid_pTvseta num_reco_pTvseta",
    "pileuprate_Ptvseta 'Pileup rate in (p_{T}-#eta) plane' num_pileup_pTvseta num_reco_pTvseta",
    "fakeratePtvseta 'Fake rate in (p_{T}-#eta) plane' num_assoc(recoToSim)_pTvseta num_reco_pTvseta fake",

    "efficPtvseta_TG 'Efficiency (TG) in p_{T}-#eta plane' TG_num_assoc(simToReco)_pTvseta TG_num_simul_pTvseta",
    "duplicatesRate_Ptvseta_TG 'Duplicates Rate (TG) in (p_{T}-#eta) plane' TG_num_duplicate_pTvseta TG_num_reco_pTvseta",
    "chargeMisIdRate_Ptvseta_TG 'Charge MisID Rate (TG) in (p_{T}-#eta) plane' TG_num_chargemisid_pTvseta TG_num_reco_pTvseta",
    "pileuprate_Ptvseta_TG 'Pileup rate (TG) in (p_{T}-#eta) plane' TG_num_pileup_pTvseta TG_num_reco_pTvseta",
    "fakeratePtvseta_TG 'Fake rate (TG) in (p_{T}-#eta) plane' TG_num_assoc(recoToSim)_pTvseta TG_num_reco_pTvseta fake",
    ),
    resolution = cms.vstring(),
    noFlowDists = cms.untracked.vstring(),
    outputFileName = cms.untracked.string("")
)

_addNoFlow(postProcessorTrack2D)

# nrec/nsim makes sense only for
# - all tracks vs. all in-time TrackingParticles
# - PV tracks vs. signal TrackingParticles
postProcessorTrackNrecVsNsim = DQMEDHarvester("DQMGenericClient",
    subDirs = cms.untracked.vstring("Tracking/TrackFromPV/*", "Tracking/TrackAllTPEffic/*"),
    efficiency = cms.vstring(
        "nrecPerNsim 'Tracks/TrackingParticles vs #eta' num_reco2_eta num_simul_eta simpleratio",
        "nrecPerNsimPt 'Tracks/TrackingParticles vs p_{T}' num_reco2_pT num_simul_pT simpleratio",
#        "nrecPerNsimPtvseta 'Tracks/TrackingParticles in (p_{T}-#eta) plane' num_reco2_pTvseta num_simul_pTvseta simpleratio",
        "nrecPerNsim_vs_pu 'Tracks/TrackingParticles vs pu' num_reco2_pu num_simul_pu simpleratio",
    ),
    resolution = cms.vstring(),
    noFlowDists = cms.untracked.vstring(),
)
_addNoFlow(postProcessorTrackNrecVsNsim)
postProcessorTrackNrecVsNsim2D = DQMEDHarvester("DQMGenericClient",
    makeGlobalEffienciesPlot = cms.untracked.bool(False),
    subDirs = cms.untracked.vstring("Tracking/TrackFromPV/*", "Tracking/TrackAllTPEffic/*"),
    efficiency = cms.vstring(
        "nrecPerNsimPtvseta 'Tracks/TrackingParticles in (p_{T}-#eta) plane' num_reco2_pTvseta num_simul_pTvseta simpleratio",
    ),
    resolution = cms.vstring(),
    noFlowDists = cms.untracked.vstring(),
)
_addNoFlow(postProcessorTrackNrecVsNsim2D)


postProcessorTrackSummary = DQMEDHarvester("DQMGenericClient",
    subDirs = cms.untracked.vstring(_defaultSubdirsSummary),
    efficiency = cms.vstring(
    "effic_vs_coll 'Efficiency vs track collection' num_assoc(simToReco)_coll num_simul_coll",
    "effic_vs_coll_allPt 'Efficiency vs track collection' num_assoc(simToReco)_coll_allPt num_simul_coll_allPt",
    "duplicatesRate_coll 'Duplicates Rate vs track collection' num_duplicate_coll num_reco_coll",
    "pileuprate_coll 'Pileup rate vs track collection' num_pileup_coll num_reco_coll",
    "fakerate_vs_coll 'Fake rate vs track collection' num_assoc(recoToSim)_coll num_reco_coll fake",

    "effic_vs_coll_TG 'Efficiency (TG) vs track collection' TG_num_assoc(simToReco)_coll TG_num_simul_coll",
    "effic_vs_coll_allPt_TG 'Efficiency (TG) vs track collection' TG_num_assoc(simToReco)_coll_allPt TG_num_simul_coll_allPt",
    "duplicatesRate_coll_TG 'Duplicates Rate (TG) vs track collection' TG_num_duplicate_coll TG_num_reco_coll",
    "pileuprate_coll_TG 'Pileup rate (TG) vs track collection' TG_num_pileup_coll TG_num_reco_coll",
    "fakerate_vs_coll_TG 'Fake rate (TG) vs track collection' TG_num_assoc(recoToSim)_coll TG_num_reco_coll fake",
    ),
    resolution = cms.vstring(),
    noFlowDists = cms.untracked.vstring(),
)
_addNoFlow(postProcessorTrackSummary)

postProcessorTrackSequence = cms.Sequence(
    postProcessorTrack+
    postProcessorTrackNrecVsNsim+
    postProcessorTrackSummary
)

from Configuration.ProcessModifiers.seedingDeepCore_cff import seedingDeepCore
postProcessorTrackDeepCore = postProcessorTrack.clone()
postProcessorTrackDeepCore.subDirs.extend(["Tracking/JetCore/*"])
seedingDeepCore.toReplaceWith(postProcessorTrack,postProcessorTrackDeepCore)
postProcessorTrackSummaryDeepCore = postProcessorTrackSummary.clone()
postProcessorTrackSummaryDeepCore.subDirs.extend(["Tracking/JetCore/*"])
seedingDeepCore.toReplaceWith(postProcessorTrackSummary,postProcessorTrackSummaryDeepCore)
postProcessorTrack2DDeepCore = postProcessorTrack2D.clone()
postProcessorTrack2DDeepCore.subDirs.extend(["Tracking/JetCore/*"])
seedingDeepCore.toReplaceWith(postProcessorTrack2D,postProcessorTrack2DDeepCore)


fastSim.toModify(postProcessorTrack, subDirs = [e for e in _defaultSubdirs if e not in ["Tracking/TrackGsf/*","Tracking/TrackConversion/*"]])
fastSim.toModify(postProcessorTrackSummary, subDirs = [e for e in _defaultSubdirsSummary if e not in ["Tracking/TrackGsf","Tracking/TrackConversion"]])

#######
# Define a standalone seuquence to support the Standalone harvesting mode
# see https://twiki.cern.ch/twiki/bin/view/CMSPublic/SWGuideMultiTrackValidator#cmsDriver_MTV_alone_i_e_standalone for more information
########

postProcessorTrackStandalone = postProcessorTrack.clone(
    subDirs = _defaultSubdirs+["Tracking/TrackBHadron/*"]
)
postProcessorTrackSummaryStandalone = postProcessorTrackSummary.clone(
    subDirs = _defaultSubdirs+["Tracking/TrackBHadron"]
)

postProcessorTrackSequenceStandalone = cms.Sequence(
    postProcessorTrackStandalone+
    postProcessorTrackNrecVsNsim+
    postProcessorTrackSummaryStandalone
)



postProcessorTrackPhase2 = postProcessorTrack.clone()
postProcessorTrackPhase2.subDirs.extend(["Tracking/TrackTPEtaGreater2p7/*"])
postProcessorTrackSummaryPhase2 = postProcessorTrackSummary.clone()
postProcessorTrackSummaryPhase2.subDirs.extend(["Tracking/TrackTPEtaGreater2p7/*"])

from Configuration.Eras.Modifier_phase2_tracker_cff import phase2_tracker
phase2_tracker.toReplaceWith(postProcessorTrack,postProcessorTrackPhase2)
phase2_tracker.toReplaceWith(postProcessorTrackSummary,postProcessorTrackSummaryPhase2)

from Configuration.ProcessModifiers.displacedTrackValidation_cff import displacedTrackValidation
postProcessorTrackDisplaced = postProcessorTrack.clone()
postProcessorTrackDisplaced.subDirs.extend(["Tracking/TrackDisplaced/*"])
postProcessorTrackSummaryDisplaced = postProcessorTrackSummary.clone()
postProcessorTrackSummaryDisplaced.subDirs.extend(["Tracking/TrackDisplaced/*"])
displacedTrackValidation.toReplaceWith(postProcessorTrack,postProcessorTrackDisplaced)
displacedTrackValidation.toReplaceWith(postProcessorTrackSummary,postProcessorTrackSummaryDisplaced)

from Configuration.ProcessModifiers.pp_on_AA_cff import pp_on_AA

_defaultSubdirsHIon =  _defaultSubdirs + ["Tracking/HIPixelTrack/*"]

(pp_on_AA & ~phase2_tracker).toModify(postProcessorTrack,subDirs = _defaultSubdirsHIon)
(pp_on_AA & ~phase2_tracker).toModify(postProcessorTrack2D,subDirs = _defaultSubdirsHIon)
(pp_on_AA & ~phase2_tracker).toModify(postProcessorTrackSummary,subDirs = _defaultSubdirsHIon)


postProcessorTrackTrackingOnly = postProcessorTrack.clone()
postProcessorTrackTrackingOnly.subDirs.extend(["Tracking/TrackBHadron/*", "Tracking/TrackSeeding/*", "Tracking/PixelTrack/*", "Tracking/PixelTrackFromPV/*", "Tracking/PixelTrackFromPVAllTP/*", "Tracking/PixelTrackBHadron/*"])
postProcessorTrackSummaryTrackingOnly = postProcessorTrackSummary.clone()
postProcessorTrackSummaryTrackingOnly.subDirs.extend(["Tracking/TrackBHadron", "Tracking/TrackSeeding", "Tracking/PixelTrack", "Tracking/PixelTrackFromPV", "Tracking/PixelTrackFromPVAllTP", "Tracking/PixelTrackBHadron"])

postProcessorTrackTrackingOnlyHIon = postProcessorTrackTrackingOnly.clone()
postProcessorTrackTrackingOnlyHIon.subDirs.extend(["Tracking/HIPixelTrack/*"])

postProcessorTrackSummaryTrackingOnlyHIon = postProcessorTrackSummaryTrackingOnly.clone()
postProcessorTrackSummaryTrackingOnlyHIon.subDirs.extend(["Tracking/HIPixelTrack"])

(pp_on_AA & ~phase2_tracker).toReplaceWith(postProcessorTrackTrackingOnly,postProcessorTrackTrackingOnlyHIon)
(pp_on_AA & ~phase2_tracker).toReplaceWith(postProcessorTrackSummaryTrackingOnly,postProcessorTrackSummaryTrackingOnlyHIon)

postProcessorTrackSequenceTrackingOnly = cms.Sequence(
    postProcessorTrackTrackingOnly+
    postProcessorTrackNrecVsNsim+
    postProcessorTrackSummaryTrackingOnly
)

fastSim.toModify(postProcessorTrackTrackingOnly,subDirs = [e for e in _defaultSubdirs if e not in ["Tracking/TrackGsf/*","Tracking/TrackConversion/*","Tracking/TrackBHadron/*"]])
fastSim.toModify(postProcessorTrackSummaryTrackingOnly,subDirs = [e for e in _defaultSubdirsSummary if e not in ["Tracking/TrackGsf","Tracking/TrackConversion","Tracking/TrackBHadron"]])

# Detailed pull diagnostics harvested only when the vector-hit-seeded validation books them, by the
# standard and the tracking-only post-processors alike
from Configuration.ProcessModifiers.phase2CAVectorHits_cff import phase2CAVectorHits
_detailedPullSlices = [
    "h_ptpullnhits 'p_{T} Pull vs nhits' ptpull_vs_nhits",
    "h_dxypullnhits 'd_{xy} Pull vs nhits' dxypull_vs_nhits",
    "h_dzpullnhits 'd_{z} Pull vs nhits' dzpull_vs_nhits",
    "h_dxypulldxyerr 'd_{xy} Pull vs #sigma(d_{xy})' dxypull_vs_dxyerr",
    "h_dzpulldzerr 'd_{z} Pull vs #sigma(d_{z})' dzpull_vs_dzerr",
    "h_ptpullpterr 'p_{T} Pull vs #sigma(p_{T})/p_{T}' ptpull_vs_pterr",
    "h_dxypulldxysim 'd_{xy} Pull vs d_{xy}^{sim}' dxypull_vs_dxysim",
    "h_dzpulldzsim 'd_{z} Pull vs d_{z}^{sim}' dzpull_vs_dzsim",
]
_postProcessorTrackDetailedPulls = postProcessorTrack.clone()
_postProcessorTrackDetailedPulls.resolution.extend(_detailedPullSlices)
phase2CAVectorHits.toReplaceWith(postProcessorTrack, _postProcessorTrackDetailedPulls)
_postProcessorTrackTrackingOnlyDetailedPulls = postProcessorTrackTrackingOnly.clone()
_postProcessorTrackTrackingOnlyDetailedPulls.resolution.extend(_detailedPullSlices)
phase2CAVectorHits.toReplaceWith(postProcessorTrackTrackingOnly, _postProcessorTrackTrackingOnlyDetailedPulls)
