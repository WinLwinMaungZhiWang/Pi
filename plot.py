import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import pandas as pd
import pandas as pd
fig_width_pt = 390.0  # Get this from LaTeX using \showthe\columnwidth
inches_per_pt = 1.0/72.27               # Convert pt to inch
golden_mean = 2.0/(np.sqrt(5)+1.0)         # Aesthetic ratio
fig_width = fig_width_pt*inches_per_pt  # width in inches
fig_height = fig_width*golden_mean      # height in inches
fig_size =  [fig_width,fig_height]
params = {'backend': 'pdf',
         'axes.labelsize': 14,
         'font.size': 14,
         'legend.fontsize': 8,
         'xtick.labelsize': 12,
         'ytick.labelsize': 12,
         'lines.linewidth': 1,
         'lines.markersize': 2,
         'text.usetex': True,
         'figure.figsize': fig_size}
plt.rcParams.update(params)

sns.set_style('ticks')
sns.set_palette('colorblind')

exp_data = [
    (0.0200, 0.002893),
    (0.0500, 0.004198),
    (0.1000, 0.008395),
    (0.2000, 0.01679),
    (0.5000, 0.04197),
    (1.0000, 0.08395),
    (1.5000, 0.1259),
    (2.0000, 0.1679)
]
exp_df = pd.DataFrame(exp_data, columns=["eta", "j_exp"])

# -------------------------------
# 2. Simulated data (x = overpotential, y = current density)
# -------------------------------
sim_data = [
    (0.000, 0.002893),
    (0.002, 0.003180),
    (0.004, 0.003466),
    (0.006, 0.003753),
    (0.008, 0.004039),
    (0.010, 0.004326),
    (0.012, 0.004612),
    (0.014, 0.004899),
    (0.016, 0.005185),
    (0.018, 0.005472),
    (0.020, 0.005758),
    (0.022, 0.006045),
    (0.024, 0.006331),
    (0.026, 0.006618),
    (0.028, 0.006904),
    (0.030, 0.007191),
    (0.032, 0.007477),
    (0.034, 0.007764),
    (0.036, 0.008050),
    (0.038, 0.008337),
    (0.040, 0.008623),
    (0.042, 0.008910),
    (0.044, 0.009196),
    (0.046, 0.009483),
    (0.048, 0.009769),
    (0.050, 0.010056),
    (0.052, 0.010342),
    (0.054, 0.010629),
    (0.056, 0.010915),
    (0.058, 0.011202),
    (0.060, 0.011488),
    (0.062, 0.011775),
    (0.064, 0.012061),
    (0.066, 0.012348),
    (0.068, 0.012634),
    (0.070, 0.012921),
    (0.072, 0.013207),
    (0.074, 0.013494),
    (0.076, 0.013780),
    (0.078, 0.014067),
    (0.080, 0.014353),
    (0.082, 0.014640),
    (0.084, 0.014926),
    (0.086, 0.015213),
    (0.088, 0.015499),
    (0.090, 0.015786),
    (0.092, 0.016072),
    (0.094, 0.016359),
    (0.096, 0.016645),
    (0.098, 0.016932),
    (0.100, 0.017218),
    (0.102, 0.017505),
    (0.104, 0.017791),
    (0.106, 0.018078),
    (0.108, 0.018364),
    (0.110, 0.018651),
    (0.112, 0.018937),
    (0.114, 0.019224),
    (0.116, 0.019510),
    (0.118, 0.019797),
    (0.120, 0.020083),
    (0.122, 0.020370),
    (0.124, 0.020656),
    (0.126, 0.020943),
    (0.128, 0.021229),
    (0.130, 0.021516),
    (0.132, 0.021802),
    (0.134, 0.022089),
    (0.135, 0.022232)
]
sim_df = pd.DataFrame(sim_data, columns=["eta", "j_sim"])





# -------------------------------
# 5. Plot curves
# -------------------------------
#plt.figure(figsize=(7,5))

t = [0, 10, 20, 30, 40, 50, 60, 70]
T_exp = [56.3, 57.5, 58.7, 59.7, 60.7, 61.3, 62.2, 62.9]

T_simK = [299.45, 321.398, 333.744, 345.021, 355.637, 365.783, 375.562, 385.034]

T_simC = [T - 273.15 for T in T_simK]
T_cpu = [ 60.6, 71.6, 73.6, 74.35, 77.1,  79.3, 80.95, 81.5]
plt.plot(t, T_exp,  "-", label="Experiment")
plt.plot(t, T_simC,  "-", label="Simulation")
plt.plot(t, T_cpu,  "-", label="CPU")
plt.xlabel("time [s]")
plt.ylabel("T ['C]")
plt.legend()

plt.tight_layout()

plt.savefig('plot.pdf')

























