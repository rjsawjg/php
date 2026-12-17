import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

#pip install numpy matplotlib

X = np.array([[150,40],[140,35],[155,45],[185,95],[145,40],
              [195,100],[180,95],[170,80],[160,90]], dtype=float)
lam = np.linalg.eigvalsh(X.T @ X / len(X))[-1]
limit = 2 / lam
steps = np.arange(11)
plt.style.use('dark_background')
fig, (ax, hist) = plt.subplots(1, 2, figsize=(12, 7), gridspec_kw={'width_ratios':[1.6,1]})
fig.patch.set_facecolor('#10151f')
fig.subplots_adjust(left=.09, right=.96, top=.72, bottom=.25, wspace=.32)
for a in (ax, hist):
    a.set_facecolor('#182130')
    a.grid(alpha=.16)
    for spine in a.spines.values():
        spine.set_color('#39465a')
fig.text(.09,.94,'Градиентный спуск',fontsize=24,weight='bold')
fig.text(.09,.89,f'λ max = {lam:.2f}   |   Граница устойчивости α = {limit:.8f}',color='#aab8ca',fontsize=11)
rate_text = fig.text(.09,.80,'',fontsize=17,weight='bold')
q_text = fig.text(.44,.80,'',fontsize=17,weight='bold')
status = fig.text(.09,.755,'',fontsize=12)
curve, = ax.plot([],[],color='#80aaff',lw=2.5)
path, = ax.plot([],[],'o--',lw=1.5,ms=6)
ax.axvline(0,color='#8291a6',ls=':',alpha=.6)
ax.set(xlabel='Отклонение от оптимального веса',ylabel='Относительная потеря',title='Траектория на параболе')
loss_line, = hist.plot([],[],'o-',lw=2,ms=4)
hist.set(xlabel='Итерация',ylabel='Q / Q₀',title='Изменение ошибки',yscale='log',xlim=(0,10))
slider = Slider(fig.add_axes([.12,.14,.72,.035]),'α',0,.0001,valinit=.00003,valstep=.0000001,valfmt='%.7f',color='#80aaff')
reset = Button(fig.add_axes([.12,.045,.18,.055]),'Сброс',color='#253449',hovercolor='#405779')
optimal = Button(fig.add_axes([.33,.045,.27,.055]),'q = 0',color='#253449',hovercolor='#405779')
fig.text(.63,.065,'10 итераций • одно направление',fontsize=10,color='#aab8ca')

def update(alpha):
    q = 1 - alpha * lam
    w = -q ** steps
    losses = w*w
    if np.isclose(q,0,atol=1e-12):
        label,color = 'Минимум за один шаг','#4ade80'
    elif np.isclose(abs(q),1,atol=1e-12,rtol=0):
        label,color = 'Граница устойчивости','#fbbf24'
    elif abs(q)>1:
        label,color = 'Расходимость','#fb7185'
    else:
        label,color = ('Сходимость с колебаниями' if q<0 else 'Плавная сходимость'),'#4ade80'
    extent = max(1.25, np.max(np.abs(w))*1.12)
    x = np.linspace(-extent,extent,600)
    curve.set_data(x,x*x)
    path.set_data(w,losses)
    path.set_color(color)
    ax.set_xlim(-extent,extent)
    ax.set_ylim(-.04*extent**2,1.06*extent**2)
    # Нулевые потери отображаются на нижней границе логарифмической шкалы.
    loss_line.set_data(steps,np.maximum(losses,1e-16))
    loss_line.set_color(color)
    hist.set_ylim(1e-17,max(2,losses.max()*2))
    rate_text.set_text(f'Learning rate: {alpha:.7f}')
    q_text.set_text(f'q = {q:+.5f}')
    q_text.set_color(color)
    status.set_text(label)
    status.set_color(color)
    fig.canvas.draw_idle()

slider.on_changed(update)
reset.on_clicked(lambda event: slider.reset())
def set_optimal(event):
    slider.set_val(1/lam)
optimal.on_clicked(set_optimal)
update(slider.val)
plt.show()
