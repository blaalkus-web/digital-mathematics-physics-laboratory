import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
def animate(dfrm):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10,5))
    ax1.set_aspect('equal')
    ax1.set_xlim(-1.2, 1.2)
    ax1.set_ylim(-1.2, 1.2)
    ax1.set_title("Circular Motion")
    line1, = ax1.plot([], [], lw=2)
    ax2.set_xlim(-1, 41)
    ax2.set_ylim(-1.2, 1.2)
    ax2.set_xlabel("Time")
    ax2.set_ylabel("Height")
    ax2.set_title("Height vs Time")
    line2, = ax2.plot([], [], lw=4)
    def update(i):
        current_data = dfrm.iloc[:i]
        line1.set_data(current_data['cosine'], current_data['sine'])
        line2.set_data(current_data.index, current_data['sine'])
        return line1, line2
    plt.tight_layout()
    ani = FuncAnimation(fig, update, frames=len(dfrm)+1, interval=1000, repeat=True)
    return plt

def derivative(dfrm):
    x = dfrm["theta"]
    y = dfrm["sine"]
    dbydx = dfrm["diff"]
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10,8))
#    ax1.plot(x[:-1], y[:-1], color="lightgray")
    moving1, = ax1.plot([], [], 'ro', markersize=8)
    moving2, = ax1.plot([], [], 'bo', markersize=8)
    secant, = ax1.plot([], [], 'g-')
    ax1.set_title("Sine Wave")
    ax1.set_xlim(0, 6.4)
    ax1.set_ylim(-1.2,1.2)
    ax2.plot(x[:-1], dbydx[:-1], 'k--')
    approx_line, = ax2.plot([], [], 'ro-', label="Finite Difference")
    ax2.set_title("Derivative being constructed")
#    ax2.set_ylim(0, 6.3)
#    ax2.set_ylim(-1.2, 1.2)
    ax2.legend()
    xplot=[]
    yplot=[]
    def update(i):
        x1 = x[i]
        x2 = x[i+1]
        y1 = y[i]
        y2 = y[i+1]
        moving1.set_data([x1],[y1])
        moving2.set_data([x2],[y2])
        secant.set_data([x1,x2],[y1,y2])
        xplot.append(x1)
        yplot.append(dbydx[i])
        approx_line.set_data(xplot,yplot)
        return moving1,moving2,secant,approx_line
    anim = FuncAnimation(
        fig,
        update,
        frames=len(y)-1,
        interval=2000,
        repeat=False
    )
    plt.tight_layout()
    plt.grid(True)
    return plt