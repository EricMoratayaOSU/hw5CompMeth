import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

def ff(Re, rr, CBEQN=False):
    if(CBEQN):
        cb=lambda f: 1.0/np.sqrt(f) + 2.0*np.log10(rr/3.7 + 2.51/(Re*np.sqrt(f)))
        result= fsolve(cb, 0.02)
        return result[0]
    else:
        return 64/Re

def plotMoody(plotPoint=False, pt=(0,0)):
    ReValsCB=np.logspace(np.log10(4000.0), np.log10(1E8), 100)
    ReValsL=np.logspace(np.log10(600.0),np.log10(2000.0),20)
    ReValsTrans=np.logspace(np.log10(2000.0), np.log10(4000.0), 20)
    
    rrVals=np.array([0,1E-6,5E-6,1E-5,5E-5,1E-4,2E-4,4E-4,6E-4,8E-4,1E-3,2E-3,4E-3,6E-3,8E-8,1.5E-2,2E-2,3E-2,4E-2,5E-2])

    ffLam=np.array([ff(Re, 0) for Re in ReValsL])
    ffTrans=np.array([ff(Re, 0) for Re in ReValsTrans])

    ffCB=np.array([[ff(Re, relRough, CBEQN=True) for Re in ReValsCB] for relRough in rrVals])

    plt.loglog(ReValsL, ffLam, 'k-')
    plt.loglog(ReValsTrans, ffTrans, 'k--')
    for nRelR in range(len(ffCB)):
        plt.loglog(ReValsCB, ffCB[nRelR], color='k', label=nRelR)
        plt.annotate(xy=(ReValsCB[-1], ffCB[nRelR][-1]), text=rrVals[nRelR])

    plt.xlim(600,1E8)
    plt.ylim(0.008, 0.10)
    
    ax = plt.gca()
    ax.tick_params(axis='both', which='both', direction='in', top=True, right=True, labelsize=12)
    ax.tick_params(axis='both', grid_linewidth=1, grid_linestyle='solid', grid_alpha=0.5)
    ax.tick_params(axis='y', which='minor')
    ax.yaxis.set_minor_formatter(FormatStrFormatter("%.3f"))
    plt.grid(which='both')
    
    if(plotPoint):
        plt.plot(pt[0], pt[1], marker='o', markersize=12, markeredgecolor='red', markerfacecolor='none')

    plt.show()

def main():
    plotMoody()

if __name__=="__main__":
    main()