# funkcijas oberbeka iekartai (lab. darbs 1.5)
# visur SI vienibas: m, kg, s

import csv
import math

import numpy as np

G_M_S2 = 9.81

# stjudenta koef. pie beta = 0.95
STJUDENTA_KOEF = {2: 12.71, 3: 4.30, 4: 3.18, 5: 2.78, 6: 2.57, 7: 2.45, 8: 2.36, 9: 2.31, 10: 2.26}
STJUDENTA_KOEF_BEZGALIGS = 1.96


def nolasit_konstantes(fails):
    konstantes = {}
    with open(fails, 'r', newline='', encoding='utf-8') as f:
        for rinda in csv.DictReader(f):
            kluda = float(rinda['kluda']) if rinda['kluda'] else 0.0
            konstantes[rinda['lielums']] = (float(rinda['vertiba']), kluda)
    return konstantes


def nolasit_merijumus(fails):
    # parveido uz kg, m
    m0_kg, R_m, t_s = [], [], []
    with open(fails, 'r', newline='', encoding='utf-8') as f:
        for rinda in csv.DictReader(f):
            m0_kg.append(float(rinda['m0_g']) / 1000)
            R_m.append(float(rinda['R_cm']) / 100)
            t_s.append(float(rinda['t_s']))
    return np.array(m0_kg), np.array(R_m), np.array(t_s)


# tieso merijumu kluda pec Matem_apstr
def tieso_merijumu_kluda(vertibas, pamatkluda):
    N = len(vertibas)
    x_vid = sum(vertibas) / N
    s_x = math.sqrt(sum((x - x_vid)**2 for x in vertibas) / (N * (N - 1)))
    dx_s = s_x * STJUDENTA_KOEF[N]  # gadijuma
    dx_delta = pamatkluda / 3 * STJUDENTA_KOEF_BEZGALIGS  # instrumenta

    # ja viena 3x lielaka nem to, citadi saskaita
    if dx_s >= 3 * dx_delta:
        dx = dx_s
    elif dx_delta >= 3 * dx_s:
        dx = dx_delta
    else:
        dx = math.sqrt(dx_s**2 + dx_delta**2)
    return {'x_vid': x_vid, 's_x': s_x, 'dx_s': dx_s, 'dx_delta': dx_delta, 'dx': dx}


# x = (x_vid ± dx), kludu noapalo lidz 2 cipariem
def rezultata_pieraksts(nosaukums, x, dx, mervieniba):
    cipari = max(0, 1 - math.floor(math.log10(dx)))
    epsilon = dx / x * 100
    eps_cipari = max(0, 1 - math.floor(math.log10(epsilon)))
    atstarpe = '' if mervieniba.startswith('·') else ' '
    teksts = (f'{nosaukums} = ({x:.{cipari}f} ± {dx:.{cipari}f}){atstarpe}{mervieniba},   '
              f'ε = {epsilon:.{eps_cipari}f} % pie β = 0,95')
    return teksts.replace('.', ',')


def paatrinajums_m_s2(h_m, t_s):
    # (3)
    return 2 * h_m / t_s**2


def inerces_moments_kg_m2(m0_kg, r_m, h_m, t_s, g=G_M_S2):
    # (4)
    return m0_kg * r_m**2 * (g * t_s**2 / (2 * h_m) - 1)


def viena_atsvara_moments_kg_m2(I, I0):
    # (5)
    return (I - I0) / 4


def inerces_kluda(m0_kg, r_m, h_m, t_s, dr_m, dh_m, dt_s, g=G_M_S2):
    # kluda ar parcialajiem atvasinajumiem, m0 un g precizi
    dI_dt = m0_kg * r_m**2 * g * t_s / h_m
    dI_dh = m0_kg * r_m**2 * g * t_s**2 / (2 * h_m**2)
    dI_dr = 2 * m0_kg * r_m * (g * t_s**2 / (2 * h_m) - 1)

    ieguldijumi = {'t': dI_dt * dt_s, 'h': dI_dh * dh_m, 'r': dI_dr * dr_m}
    dI = np.sqrt(ieguldijumi['t']**2 + ieguldijumi['h']**2 + ieguldijumi['r']**2)
    return dI, ieguldijumi


def atsvara_Ic_kg_m2(m_kg, rho_m, L_m):
    # cilindrs
    return m_kg * (rho_m**2 / 4 + L_m**2 / 12)
