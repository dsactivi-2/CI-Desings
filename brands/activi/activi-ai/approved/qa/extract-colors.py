from pathlib import Path
import numpy as np
import png


def pixels(path, alpha):
    reader = png.Reader(filename=str(path))
    width, height, rows, _ = reader.asRGBA8() if alpha else reader.asRGB8()
    return np.vstack([np.asarray(row, dtype=np.uint8) for row in rows]).reshape(
        height, width, 4 if alpha else 3
    )


src = Path.home() / 'Downloads/Sortiert/Bilder'
a = pixels(src/'activi-a-ai-logo-gradient-transparent.png', True)
w = pixels(src/'activi-a-ai-logo-gradient-white.png', False)
y,x = np.indices(a.shape[:2])
inside = (a[:,:,3]>250) & (w[:,:,0]<46) & (y<757) & (x>180)
def hx(rgb): return '#%02X%02X%02X'%tuple(np.rint(rgb).astype(int))
for left,top,end in [(True,171,764),(False,318,764)]:
    sel = inside & ((x+.548*y<755)==left)
    X,Y = x[sel]+.5,y[sel]+.5
    rgb = a[sel,:3].astype(float)
    def fit(m):
        t = (Y-top+m*(X-(512 if left else 592)))/(end-top+m*((191-512) if left else (834-592)))
        j = np.clip(np.round(t*12),0,12).astype(int)
        colors = np.array([np.median(rgb[j==i],axis=0) if (j==i).any() else rgb[j==j.min() if i<j.min() else j==j.max()].mean(0) for i in range(13)])
        return np.mean((rgb-colors[j])**2),m,[hx(c) for c in colors]
    print(min(fit(m) for m in np.arange(-.8,1.41,.04)))
print('A.AI',hx(np.median(a[800:850,596:601,:3],axis=(0,1))))
