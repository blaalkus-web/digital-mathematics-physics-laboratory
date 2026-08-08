import matplotlib.pyplot as plt
def pltsncs(dfplot):
    plt.plot(dfplot["theta"], dfplot["sine"], label='y = sin(x)', color='blue', linestyle='-')
    plt.plot(dfplot["theta"], dfplot["cosine"], label='z = cos(x)', color='red', linestyle='--')
    plt.title("Sine  Cosine Waves")
    plt.xlabel("x (radians)")
    plt.ylabel("sin(x) and cos(x)")
    plt.grid(True)
    plt.legend()
    return plt