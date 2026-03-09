import hw5a as pta
import random as rnd
from matplotlib import pyplot as plt
import numpy as np

def ffPoint(Re, rr):
    if Re >= 4000:
        return pta.ff(Re, rr, CBEQN=True)
    if Re <= 2000:
        return pta.ff(Re, rr, CBEQN=False)
    
    CBff = pta.ff(Re, rr, CBEQN=True)
    Lamff = pta.ff(Re, rr, CBEQN=False)
    
    mean = Lamff + (CBff - Lamff) * ((Re - 2000) / 2000)
    sig = 0.2 * mean
    return rnd.normalvariate(mean, sig)

def PlotPoint(pts):
    old_show = plt.show
    plt.show = lambda: None
    pta.plotMoody(plotPoint=False)
    plt.show = old_show
    
    for pt in pts:
        Re, f, is_trans = pt
        marker = '^' if is_trans else 'o'
        plt.plot(Re, f, marker=marker, markersize=12, markeredgecolor='red', markerfacecolor='none')
        
    plt.show()

def main():
    pts = []
    nu = 1.08e-5

    while True:
        print("-" * 50)
        d_in_str = input("Enter pipe diameter in inches (or press Enter to quit): ")
        if not d_in_str.strip():
            print("Exiting program.")
            break
        
        try:
            d_in = float(d_in_str)
            e_mic = float(input("Enter pipe roughness in micro-inches: "))
            q_gpm = float(input("Enter flow rate in gallons/min: "))
        except ValueError:
            print("Invalid input. Please enter numerical values.")
            continue
        
        D = d_in / 12.0
        e = e_mic * 1e-6 / 12.0
        rr = e / D
        
        Q = q_gpm * 0.002228
        A = np.pi * (D ** 2) / 4.0
        V = Q / A
        
        Re = V * D / nu
        
        f = ffPoint(Re, rr)
        
        g = 32.2
        hf_L = f * (V ** 2) / (D * 2 * g)
        
        print(f"\n--- Flow Results ---")
        print(f"Reynolds Number (Re): {Re:,.2f}")
        print(f"Relative Roughness (ε/d): {rr:.6f}")
        print(f"Friction Factor (f): {f:.4f}")
        print(f"Head Loss per foot (hf/L): {hf_L:.6f} ft/ft")
        
        is_trans = 2000 < Re < 4000
        pts.append((Re, f, is_trans))
        
if __name__ == "__main__":
    main()