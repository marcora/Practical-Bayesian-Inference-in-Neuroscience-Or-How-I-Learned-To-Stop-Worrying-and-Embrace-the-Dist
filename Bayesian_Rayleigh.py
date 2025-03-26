#--------------------------------------------------------------------------------------------------------------------------------------------
# Authors: 
#   Brandon S Coventry            Wisconsin Institute for Translational Neuroengineering
# Date: 03/26/2025                       Happy Easter! Wisconsin is finally warmed today, but snow later this week.
# Purpose: This is a script to demo Rayleigh-like test for circular statistics. Used to infer parameters for circular data
# Revision History: Will be tracked in Github.
# Notes: This script is adapted from https://www.djmannion.net/circular_bayes/
#--------------------------------------------------------------------------------------------------------------------------------------------

# Dependencies for fN if running code in this file
"""
Importing all dependencies
"""
import numpy as np
import pandas as pd
from scipy import stats as stats
# import statsmodels.formula.api as smf
import pymc as pm
# import aesara
import xarray as xr
import arviz as az
# import utils as utils
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns
# import pdb
if __name__ == '__main__':
    numBurnIn = 2000     #Burning in samples help increase convergence in mcmc of the samples we are keeping
    numSamples = 5000
    #Load in your data
    df = pd.read_pickle('circularData.pkl')
    #Do any extra preprocessing below
    data = df.angle.values       #Change based on circular data
    #Set the model. Note that the prior is uniform, assuming that (mean) angular data is pulled from uniform distribution similar to a traditional Rayleigh test
    with pm.Model() as Rayleigh:
        #Uniform mu prior
        mu = pm.Uniform("mu",lower=-np.pi,upper=+np.pi,transform=pm.transforms.Circular())
        #Place a normal prior on the variance certered around 90 degrees. Tune based on prior knowledge
        sigma = pm.HalfNormal("sigma", sigma=np.radians(90))
        #Set for Von-Misses distribution. 
        kappa = 1 / (sigma ** 2)
        #Posterior uses VonMises distribution, which is the circular version (more or less) of the normal. The user should read up on this distribution to fully
        #understand simularities and differences.
        likelihood=pm.VonMises("obs",mu=mu,kappa=kappa,observed=data)

    #Run the trace!
    with Rayleigh:
        rTrace = pm.sample(numSamples,tune=numBurnIn,target_accept=0.90,chains=4,return_inferencedata=True)
    #Plot some data
    pm.plot_posterior(rTrace['mu'], point_estimate='mode', hdi_prob=0.95)
    pm.plot_posterior(rTrace['sigma'], point_estimate='mode', hdi_prob=0.95)
    #Do model checking
    # First calc model log-likelihood
    with Rayleigh:
        pm.compute_log_likelihood(rTrace)

    randomSeed = 777    #Seed for sampling the PPD
    with Rayleigh:
        # if __name__ == '__main__':
        ppc = pm.sample_posterior_predictive(rTrace, random_seed=randomSeed)
    # Plot PPC and Bayesian P-values
    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    az.plot_ppc(ppc, ax=axs[0])
    plt.show()
