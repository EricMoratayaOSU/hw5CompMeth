import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def ode_system(t, X, *params):
    A, Cd, ps, pa, V, beta, rho, Kvalve, m, y = params

    x = X[0]
    xdot = X[1]
    p1 = X[2]
    p2 = X[3]

    xddot = (p1 - p2) * A / m
    p1dot = (y * Kvalve * (ps - p1) - rho * A * xdot) * beta / (V * rho)
    p2dot = -(y * Kvalve * (p2 - pa) - rho * A * xdot) * beta / (V * rho)

    return [xdot, xddot, p1dot, p2dot]

def main():
    t = np.linspace(0, 0.02, 200)
    myargs = (4.909E-4, 0.6, 1.4E7, 1.0E5, 1.473E-4, 2.0E9, 850.0, 2.0E-5, 30, 0.002)
    
    pa = myargs[3]
    ic = [0, 0, pa, pa]
    
    sln = solve_ivp(ode_system, (t[0], t[-1]), ic, t_eval=t, args=myargs)

    xvals = sln.y[0]
    xdot = sln.y[1]
    p1 = sln.y[2]
    p2 = sln.y[3]

    plt.subplot(2, 1, 1)
    plt.plot(t, xvals, 'r-', label='$x$')
    plt.ylabel('$x$')
    plt.legend(loc='upper left')

    ax2 = plt.twinx()
    ax2.plot(t, xdot, 'b-', label=r'$\dot{x}$')
    plt.ylabel(r'$\dot{x}$')
    plt.legend(loc='lower right')
    plt.title('Piston Position and Velocity vs. Time')

    plt.subplot(2, 1, 2)
    plt.plot(t, p1, 'b-', label='$P_1$')
    plt.plot(t, p2, 'r-', label='$P_2$')
    plt.legend(loc='lower right')
    plt.xlabel('Time, s')
    plt.ylabel('$P_1, P_2 (Pa)$')
    plt.title('Pressures vs. Time')

    plt.tight_layout()
    plt.show()

if __name__=="__main__":
    main()