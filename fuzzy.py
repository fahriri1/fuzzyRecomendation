import numpy as np
import skfuzzy as fuzzy
from skfuzzy import control as ctrl

def initFuzzy():
    suhu = ctrl.Antecedent(np.arange(31,43,1), 'suhu')
    oksigen = ctrl.Antecedent(np.arange(65,105,1), 'oksigen')
    jantung = ctrl.Antecedent(np.arange(15, 145, 1), 'jantung')

    suhu['meningkat'] = fuzzy.trimf(suhu.universe, [37.5, 38, 39])
    suhu['normal'] = fuzzy.trimf(suhu.universe, [36.2, 36.8, 37.4])
    suhu['menurun'] = fuzzy.trimf(suhu.universe, [34, 35, 36.2])

    oksigen['normal'] = fuzzy.trimf(oksigen.universe, [95, 97.5, 100])
    oksigen['menurun'] = fuzzy.trimf(oksigen.universe, [90, 92.5, 95])
    oksigen['menurun drastis'] = fuzzy.trimf(oksigen.universe, [70, 80, 90])

    jantung['meningkat drastis'] = fuzzy.trimf(jantung.universe, [130, 135, 140])
    jantung['meningkat'] = fuzzy.trimf(jantung.universe, [90, 120, 140])
    jantung['normal'] = fuzzy.trimf(jantung.universe, [60, 80, 100])
    jantung['menurun'] = fuzzy.trimf(jantung.universe, [30, 50, 70])
    jantung['menurun drastis'] = fuzzy.trimf(jantung.universe, [20, 30, 40])

    hipotermia = ctrl.Consequent(np.arange(0,2,1), 'hipotermia')
    hipotermia_fasessyok = ctrl.Consequent(np.arange(0,2,1), 'hipotermia + fases syok')
    demam = ctrl.Consequent(np.arange(0,2,1), 'demam')
    infeksi_virus = ctrl.Consequent(np.arange(0,2,1), 'infeksi virus')
    meningitis = ctrl.Consequent(np.arange(0,2,1), 'meningitis')
    asma = ctrl.Consequent(np.arange(0,2,1), 'asma')
    pneumonia = ctrl.Consequent(np.arange(0,2,1), 'pneumonia')

    hipotermia['gejala'] = fuzzy.trimf(hipotermia.universe, [0,1,2])
    hipotermia_fasessyok['gejala'] = fuzzy.trimf(hipotermia_fasessyok.universe, [0,1,2])
    demam['gejala'] = fuzzy.trimf(demam.universe, [0,1,2])
    infeksi_virus['gejala'] = fuzzy.trimf(infeksi_virus.universe, [0,1,2])
    meningitis['gejala'] = fuzzy.trimf(meningitis.universe, [0,1,2])
    asma['gejala'] = fuzzy.trimf(asma.universe, [0,1,2])
    pneumonia['gejala'] = fuzzy.trimf(pneumonia.universe, [0,1,2])

    hipotermia_rule = ctrl.Rule(suhu['menurun'] & oksigen['normal'] & jantung['normal'], hipotermia['gejala'])
    hipotermia_fasessyok_rule = ctrl.Rule(suhu['menurun'] & oksigen['menurun'] & jantung['menurun'], hipotermia_fasessyok['gejala'])
    demam_rule = ctrl.Rule(suhu['meningkat'] & oksigen['normal'] & jantung['meningkat'], demam['gejala'])
    infeksi_virus_rule = ctrl.Rule(suhu['meningkat drastis'] & oksigen['normal'] & jantung['meningkat drastis'], infeksi_virus['gejala'])
    asma_rule = ctrl.Rule(suhu['normal'] & oksigen['menurun drastis'] & jantung['menurun drastis'], asma['gejala'])
    pneumonia_rule = ctrl.Rule(suhu['meningkat'] & oksigen['menurun'] & jantung['meningkat'], pneumonia['gejala'])
    meningitis_rule = ctrl.Rule(suhu['meningkat drastis'] & oksigen['menurun drastis'] & jantung['meningkat drastis'], meningitis['gejala'])

    tipping_ctrl = ctrl.ControlSystem([hipotermia_rule, hipotermia_fasessyok_rule, demam_rule,
                                       infeksi_virus_rule, asma_rule, pneumonia_rule, meningitis_rule])
    tipping = ctrl.ControlSystemSimulation(tipping_ctrl)
    return tipping

def getFuzzy(suhu_, oksigen_, jantung_):
    tipping = initFuzzy()

    tipping.input['suhu'] = suhu_
    tipping.input['oksigen'] = oksigen_
    tipping.input['jantung'] = jantung_

    tipping.compute()
    pesan = ''

    try: 
        if(tipping.output['hipotermia'] > 0):
            pesan = 'menghangatkan tubuh pasien dengan selimut tebal'
    except KeyError:
        None

    try: 
        if(tipping.output['hipotermia + fases syok'] > 0):
            pesan = 'segera ke petugas kesehatan'
    except KeyError:
        None

    try: 
        if(tipping.output['demam'] > 0):
            pesan = 'pemberian obat-obatan yang dapat menurunkan demam dan apabila masih belum ada perubahan disarankan untuk ke fasilitas tenaga medis'
    except KeyError:
        None

    try: 
        if(tipping.output['infeksi virus'] > 0):
            pesan = 'pemberian obat-obatan yang dapat menurunkan demam dan apabila masih belum ada perubahan disarankan untuk ke fasilitas tenaga medis'
    except KeyError:
        None

    try: 
        if(tipping.output['asma'] > 0):
            pesan = 'harus dibawa ke rumah sakit untuk dapat penanganan medis'
    except KeyError:
        None

    try: 
        if(tipping.output['pneumonia'] > 0):
            pesan = 'dibawa ke rumah sakit'
    except KeyError:
        None

    try: 
        if(tipping.output['meningitis'] > 0):
            pesan = 'dibawa ke rumah sakit'
    except KeyError:
        None

    return pesan
