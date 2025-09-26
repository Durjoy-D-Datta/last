import matplotlib.pyplot as plt # type: ignore

# ======================
# Signal Encoding Methods
# ======================

def unipolar_nrz(data):
    t, y = [], []
    for i, bit in enumerate(data):
        t += [i, i+1]
        y += [int(bit), int(bit)]
    return t, y


def polar_nrz(data):
    t, y = [], []
    for i, bit in enumerate(data):
        val = 1 if bit == '1' else -1
        t += [i, i+1]
        y += [val, val]
    return t, y

def polar_nrzI(data):
    t,y=[],[]
    last=1
    for i,bit in enumerate(data):
        last = -last if bit == '1' else last

        t+=[i,i+1]
        y+=[last,last]
    return t,y

def polar_rz(data):
    t, y = [], []
    for i, bit in enumerate(data):
        val = 1 if bit == '1' else -1
        t += [i, i+0.5, i+0.5, i+1]
        y += [val, val, 0, 0]
    return t, y

def manchester(data):
    t, y = [], []
    for i, bit in enumerate(data):
        if bit == '1':
            t += [i, i+0.5, i+0.5, i+1]
            y += [1, 1, -1, -1]
        else:
            t += [i, i+0.5, i+0.5, i+1]
            y += [-1, -1, 1, 1]
    return t, y

def diff_manchester(data):
    t, y = [], []
    prev = 1
    for i, bit in enumerate(data):
        if bit == '1':
            prev = -prev
        t += [i, i+0.5, i+0.5, i+1]
        y += [prev, prev, -prev, -prev]
    return t, y

def ami(data):
    t, y = [], []
    last = -1
    for i, bit in enumerate(data):
        if bit == '0':
            t += [i, i + 1]
            y += [0, 0]
        else:
            last = -last
            t += [i, i + 1]
            y += [last, last]
    return t, y

data='101010'



fig , axs =plt.subplots(7,1,figsize=(12,12),sharex=True)

signal_methods=[("unipolar",unipolar_nrz),("polar nrzl",polar_nrz),
                ("polar nrzi",polar_nrzI),("RZ",polar_rz),("Mancester",manchester),
                ("DIF MANCESTER",diff_manchester),("AMI",ami)]

for ax , (title,func) in zip(axs,signal_methods) :
    t,y=func(data)
    ax.plot(t,y,drawstyle='steps-post',linewidth=2)
    ax.set_title(title)
    ax.set_ylim(-2,2)
    ax.set_yticks([-1,0,1])
    ax.set_ylabel('voltage')
    ax.grid(True)

    for i,bit in enumerate(data):
        ax.text(i+.5,1.5,bit,color='blue',fontsize=12)

axs[-1].set_xlabel("time",fontsize=12)

plt.tight_layout()
plt.show()
   
