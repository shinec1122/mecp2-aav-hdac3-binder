import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. PRODIGY 분석 결과 CSV 불러오기
df = pd.read_csv('prodigy_binder_results.csv')
df = df.sort_values('dG (kcal/mol)', ascending=True).reset_index(drop=True)

# 2. 그래프 기본 스타일 설정
plt.rcParams['font.size'] = 10
plt.rcParams['axes.linewidth'] = 1.1

fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
fig.patch.set_facecolor('white')

# Panel A: 결합 자유 에너지 (ΔG) 막대 그래프
colors = ['#1f77b4' if c == 'binder_4' else '#8da0cb' for c in df['Candidate']]
bars1 = axes[0].bar(df['Candidate'], df['dG (kcal/mol)'], color=colors, edgecolor='black', linewidth=0.8)
axes[0].set_title('A. Predicted Binding Affinity (ΔG)', fontsize=12, fontweight='bold', pad=10)
axes[0].set_ylabel('ΔG (kcal/mol)', fontsize=11)
axes[0].set_ylim(-16.5, 0)
axes[0].axhline(-10.0, color='red', linestyle='--', linewidth=1, alpha=0.7, label='Ref (-10.0 kcal/mol)')
axes[0].tick_params(axis='x', rotation=30)
axes[0].grid(axis='y', linestyle=':', alpha=0.6)
axes[0].legend(loc='lower right', fontsize=9)
for bar in bars1:
    h = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width()/2, h - 0.5, f'{h:.1f}', ha='center', va='top', fontsize=9, fontweight='bold')

# Panel B: 계면 접촉 수(IC) vs ΔG 상관관계 산점도
axes[1].scatter(df['Intermolecular Contacts'], df['dG (kcal/mol)'],
                c=['#d62728' if c == 'binder_4' else '#1f77b4' for c in df['Candidate']],
                s=140, edgecolor='black', zorder=5)
z = np.polyfit(df['Intermolecular Contacts'], df['dG (kcal/mol)'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['Intermolecular Contacts'].min()-5, df['Intermolecular Contacts'].max()+5, 100)
axes[1].plot(x_line, p(x_line), 'k--', alpha=0.6, linewidth=1.2)

r_val = np.corrcoef(df['Intermolecular Contacts'], df['dG (kcal/mol)'])[0, 1]
axes[1].set_title(f'B. Contacts vs. ΔG (r = {r_val:.2f})', fontsize=12, fontweight='bold', pad=10)
axes[1].set_xlabel('Intermolecular Contacts (IC)', fontsize=11)
axes[1].set_ylabel('ΔG (kcal/mol)', fontsize=11)
axes[1].grid(True, linestyle=':', alpha=0.6)
for _, row in df.iterrows():
    oy = 0.45 if row['Candidate'] == 'binder_4' else 0.35
    ox = -6 if row['Candidate'] == 'binder_4' else 0
    axes[1].text(row['Intermolecular Contacts'] + ox, row['dG (kcal/mol)'] + oy,
                 row['Candidate'], fontsize=8.5, ha='center',
                 fontweight='bold' if row['Candidate'] == 'binder_4' else 'normal')

# Panel C: 1:1 평형 결합 등온선 시뮬레이션 (MST-like model)
conc_nm = np.logspace(-2.5, 4, 200)
def binding_model(L, Kd):
    return L / (Kd + L)

selected = [
    ('binder_4 (Kd = 0.05 nM)', df.loc[df['Candidate']=='binder_4', 'Kd (nM)'].values[0], '#d62728', '-'),
    ('binder_3 (Kd = 39.0 nM)', df.loc[df['Candidate']=='binder_3', 'Kd (nM)'].values[0], '#1f77b4', '--'),
    ('binder_2 (Kd = 800 nM)', df.loc[df['Candidate']=='binder_2', 'Kd (nM)'].values[0], '#7f7f7f', '-.'),
]
for label, kd, col, ls in selected:
    axes[2].plot(conc_nm, binding_model(conc_nm, kd), label=label, color=col, linestyle=ls, linewidth=2.2)

axes[2].set_xscale('log')
axes[2].set_title('C. Simulated Binding Isotherm (1:1)', fontsize=12, fontweight='bold', pad=10)
axes[2].set_xlabel('Binder Concentration [L] (nM)', fontsize=11)
axes[2].set_ylabel('Fraction Bound', fontsize=11)
axes[2].axhline(0.5, color='gray', linestyle=':', linewidth=1, alpha=0.8)
axes[2].grid(True, which='both', linestyle=':', alpha=0.5)
axes[2].legend(loc='lower right', fontsize=8.5)

plt.tight_layout()
plt.savefig('binder_analysis_summary.png', dpi=300, bbox_inches='tight')
print(f"Saved binder_analysis_summary.png (Pearson r = {r_val:.4f})")