#!/usr/bin/env python3
"""Draws figure.webp from audit_results.json. Usage: python3 make_figure.py [output.webp]. Needs numpy, matplotlib, Pillow."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

R = json.load(open(Path(__file__).with_name('audit_results.json')))
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'legend.fontsize': 8, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlelocation': 'left', 'legend.frameon': False})
BLUE, GREEN, PURPLE, ORANGE = '#1F4E79', '#009E73', '#8C4A9E', '#D55E00'
fig = plt.figure(figsize=(7.2, 5.9)); gs = fig.add_gridspec(2, 2, hspace=.42, wspace=.32, left=.15, right=.98, top=.95, bottom=.09)
letter = lambda ax, s, dx=-.18: ax.text(dx, 1.02, s, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom')

a = fig.add_subplot(gs[0, 0]); p = np.array(R['plot_pulse'], float); u = R['pulse']; h, d, g = u['height_ppm'], u['fwhm_h'], u['ingress_h']
x = np.linspace(-12, 12, 800); model = np.mean([h * np.clip((d / 2 + g / 2 - abs(x + q)) / g, 0, 1) for q in np.linspace(-.245, .245, 9)], 0)
a.axhline(0, color='#BBBBBB', lw=.8, zorder=0); a.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt='o', ms=3.2, color=BLUE, lw=.9, label='Kepler, 0.8 h means ± 1σ'); a.plot(x, model, color=ORANGE, lw=1.6, label='best-fit pulse')
a.set(xlabel='Hours from mid-pulse', ylabel='Brightness change (ppm)', xlim=(-12.4, 12.4), ylim=(-150, 470), xticks=range(-12, 13, 4), title=f"KIC 9632829, {u['passes']} passes"); a.legend(loc='upper left'); letter(a, 'a')

sub = gs[0, 1].subgridspec(3, 1, hspace=.12)
for i, (k, name, yl, top, col) in enumerate((('plot_kepler', 'Kepler', 'S/N', 10, BLUE), ('plot_wobble', 'Gaia positions', 'Δχ²', 40, GREEN), ('plot_spectra', 'Gaia spectra', 'Δ ln L', 40, PURPLE))):
    b = fig.add_subplot(sub[i]); q = np.array(R[k]); m = q[:, 1].max(); b.plot(q[:, 0], q[:, 1], color=col, lw=.9); b.plot(u['period_d'], m * 1.14, 'v', ms=5, color=ORANGE); b.set_xscale('log'); b.text(.015, .80, name, transform=b.transAxes, fontsize=8)
    b.set(xlim=(5, 62), ylim=(0, m * 1.55), ylabel=yl, yticks=[0, top]); b.set_xticks([5, 10, 20, 40]); b.set_xticklabels(['5', '10', '20', '40'] if i == 2 else []); b.minorticks_off()
    if i == 0: b.set_title('Blind period searches'); b.text(u['period_d'] * 1.09, m * 1.16, '20.77 d', fontsize=8, va='center'); letter(b, 'b')
b.set_xlabel('Trial period (days)')

e = fig.add_subplot(gs[1, 0]); rows = (('all', 'All three'), ('wobble', 'Gaia positions'), ('velocity', 'Gaia spectra'), ('pulse', 'Pulse')); e.axvspan(1.12, 1.32, color='#E9DDBF', lw=0, zorder=0); e.axvline(1.38, color='#777777', ls=(0, (4, 2)), lw=1)
for y, (k, name) in enumerate(rows):
    v = R['mass'][k]; col = ORANGE if k == 'all' else BLUE; e.plot(v['range95'], [y, y], color=col, lw=1); e.plot([v['msun'] - v['minus'], v['msun'] + v['plus']], [y, y], color=col, lw=3.2, solid_capstyle='butt'); e.plot(v['msun'], y, 'o', ms=5.5, color=col, mec='white', mew=.7)
e.set(yticks=range(4), yticklabels=[r[1] for r in rows], ylim=(-.6, 3.95), xlim=(.7, 4.5), xlabel='Companion mass (M$_☉$)', title='Companion of KIC 9632829'); e.text(1.44, 3.6, 'white dwarf limit', fontsize=8, va='center'); letter(e, 'c', -.36)

f = fig.add_subplot(gs[1, 1]); f.axhline(0, color='#BBBBBB', lw=.8, zorder=0); f.axvline(0, color='#BBBBBB', lw=.8, zorder=0); f.plot(0, 0, '*', ms=13, color=ORANGE, zorder=5); f.annotate('needed for\nlensing', (0, 0), xytext=(11, 9), textcoords='offset points', fontsize=8, va='center')
for k, mk, col, off, ha in ((5015667, 'o', BLUE, (-6, -12), 'right'), (2161250, 's', GREEN, (-7, 7), 'right'), (4751561, 'D', PURPLE, (8, 9), 'left')):
    o = R[f'orbit_{k}']; X, Y = o['conjunction_minus_pulse_d'], o['degrees_from_edge_on']; f.errorbar(X[0], Y[0], Y[1], X[1], fmt=mk, ms=5, color=col, lw=1.1); f.annotate(f'KIC {k}', (X[0], Y[0]), xytext=off, textcoords='offset points', ha=ha, fontsize=8)
f.set(xlabel='Gaia alignment minus pulse date (days)', ylabel='Tilt from edge-on (degrees)', xlim=(-215, 215), ylim=(-1.4, 11.5), yticks=range(0, 11, 2), xticks=[-200, -100, 0, 100, 200], title='The three single-pulse stars'); letter(f, 'd')

fig.set_dpi(200); fig.canvas.draw(); Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=88, method=6)
