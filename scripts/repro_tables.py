"""Reproduce Tables 3 and 4 of the Ookla paper (50 ms bins) from Rocky's
aggregated configuration files, and compare them with the published values.
Also sweep every bin size across all nine servers.

Usage:  python3 repro_tables.py <folder with the *_aggregated_configuration_data.csv files> [out_folder]
"""
import sys, glob, re, os
import numpy as np, pandas as pd

folder = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else '.'
NAMES = {'merit':'ME','michwave':'MI','webnx':'WE','dallas':'DA','denver':'DE',
         'rackoona':'RA','lansing':'LA','fairbanks':'FA','spacelink':'SP'}
ORDER = ['ME','MI','WE','DA','DE','RA','LA','FA','SP']

fr = []
for f in sorted(glob.glob(os.path.join(folder, '*_aggregated_configuration_data.csv'))):
    s = re.search(r'\d-(\w+?)_aggregated', os.path.basename(f)).group(1)
    d = pd.read_csv(f); d['server'] = NAMES[s]; fr.append(d)
D = pd.concat(fr, ignore_index=True)

# Model -> (all_data, column).  Mapping confirmed against Merit rows of Tables 3 and 4.
MODELS = {
 'ALL_NF':    (True,  'strict_mean_throughput_mbps'),
 'ALL_CS':    (True,  'strict_mean_throughput_mbps_dbscan_only'),
 'ALL_CS-1G': (True,  'strict_mean_throughput_mbps_dbscan_and_1gbps'),
 'MAX_NF':    (False, 'strict_mean_throughput_mbps'),
 'MAX_CS':    (False, 'strict_mean_throughput_mbps_dbscan_only'),
 'MAX_CS-1G': (False, 'strict_mean_throughput_mbps_dbscan_and_1gbps'),
}
# unfiltered models live in artifact_filter == False rows, filtered ones in True rows
AF = {'NF': False, 'CS': True, 'CS-1G': True}

def model_values(df, model):
    ad, col = MODELS[model]
    af = AF[model.split('_', 1)[1]]
    g = df[(df.all_data == ad) & (df.artifact_filter == af)]
    return g.set_index('test_name')[col]

def bad_runs(server, direction):
    """Spacelink download: the paper drops the two runs with insufficient data (~0.2 Mbps).
    Spacelink upload uses all ten runs (this reproduces the published 94.4 Mbps / CoV 28.1)."""
    if server != 'SP' or direction != 'download': return set()
    x = D[(D.server=='SP') & (D.test_direction=='download') & (D.bin_size_ms==50) & (D.all_data) & (~D.artifact_filter)]
    return set(x[x.bulk_throughput_mbps < 10].test_name)

def table(bin_ms, models, ddof=1):
    rows = []
    for s in ORDER:
        for dirn in ['download', 'upload']:
            x = D[(D.server==s)&(D.test_direction==dirn)&(D.bin_size_ms==bin_ms)]
            x = x[~x.test_name.isin(bad_runs(s, dirn))]
            bulk = x[(x.all_data)&(~x.artifact_filter)].set_index('test_name').bulk_throughput_mbps.mean()
            r = {'server': s, 'direction': dirn, 'n_runs': x.test_name.nunique(), 'bulk': bulk}
            for m in models:
                v = model_values(x, m)
                r[m+'_mean'] = v.mean()
                r[m+'_CoV'] = v.std(ddof=ddof)/v.mean()*100
                r[m+'_delta%'] = (v.mean()-bulk)/bulk*100
            rows.append(r)
    return pd.DataFrame(rows)

# ---------- published values (Tables 3 and 4), 50 ms, mean/CoV for NF, CS, CS-1G ----------
PUB = {
 'ALL': {
  'ME': {'download':[(852.0,3.2),(860.2,3.4),(860.2,3.4)],'upload':[(938.1,0.5),(922.2,1.2),(804.4,1.7)]},
  'MI': {'download':[(814.7,3.6),(819.4,3.6),(819.4,3.6)],'upload':[(920.9,1.0),(910.5,1.1),(833.5,3.0)]},
  'WE': {'download':[(390.8,9.2),(388.9,9.3),(388.9,9.3)],'upload':[(114.2,11.7),(89.4,9.8),(89.4,9.8)]},
  'DA': {'download':[(601.0,6.9),(601.4,7.1),(601.2,7.1)],'upload':[(127.4,20.2),(103.6,25.1),(103.3,24.4)]},
  'DE': {'download':[(906.2,1.3),(834.0,4.1),(558.3,3.9)],'upload':[(132.3,13.0),(109.3,14.3),(109.3,14.3)]},
  'RA': {'download':[(901.1,0.9),(831.2,5.2),(565.8,3.6)],'upload':[(793.5,19.7),(779.4,20.1),(677.1,15.3)]},
  'LA': {'download':[(198.5,13.9),(196.9,14.1),(196.9,14.1)],'upload':[(453.2,25.0),(431.5,26.3),(404.6,24.6)]},
  'FA': {'download':[(160.5,8.6),(155.6,9.4),(155.6,9.4)],'upload':[(577.4,23.3),(557.0,23.9),(528.5,20.6)]},
  'SP': {'download':[(179.6,11.7),(171.9,12.7),(171.9,12.7)],'upload':[(94.4,28.1),(81.3,30.4),(81.3,30.4)]}},
 'MAX': {
  'ME': {'download':[(855.2,3.3),(862.5,3.1),(862.4,3.1)],'upload':[(1032.8,1.5),(1020.0,2.9),(876.9,1.9)]},
  'MI': {'download':[(820.6,3.7),(830.5,3.9),(830.5,3.9)],'upload':[(986.2,2.3),(968.1,2.4),(889.2,1.9)]},
  'WE': {'download':[(394.9,9.4),(390.8,9.1),(390.8,9.1)],'upload':[(124.8,15.4),(102.1,11.5),(101.4,11.2)]},
  'DA': {'download':[(615.2,7.1),(609.8,7.1),(609.8,7.1)],'upload':[(139.3,21.7),(117.6,25.2),(116.3,22.8)]},
  'DE': {'download':[(880.5,2.0),(814.5,6.5),(545.2,4.5)],'upload':[(152.4,20.2),(126.4,24.2),(126.4,24.2)]},
  'RA': {'download':[(874.5,2.3),(795.0,4.6),(569.2,5.1)],'upload':[(919.6,17.8),(912.3,18.3),(784.0,14.6)]},
  'LA': {'download':[(201.5,14.0),(197.6,14.1),(197.6,14.1)],'upload':[(502.4,25.5),(480.3,28.2),(454.4,25.8)]},
  'FA': {'download':[(165.2,9.2),(162.7,8.8),(162.7,8.8)],'upload':[(712.5,24.2),(684.9,26.3),(644.8,23.0)]},
  'SP': {'download':[(195.0,12.4),(187.1,12.3),(187.1,12.3)],'upload':[(104.4,35.9),(87.6,35.1),(87.6,35.1)]}}}

def compare(sel, ddof):
    models = [f'{sel}_NF', f'{sel}_CS', f'{sel}_CS-1G']
    T = table(50, models, ddof)
    recs = []
    for _, r in T.iterrows():
        for i, m in enumerate(models):
            pm, pc = PUB[sel][r.server][r.direction][i]
            recs.append({'table': 3 if sel=='ALL' else 4, 'server': r.server, 'direction': r.direction, 'model': m,
                         'paper_mean': pm, 'mine_mean': round(r[m+'_mean'], 1),
                         'paper_CoV': pc, 'mine_CoV': round(r[m+'_CoV'], 1),
                         'delta_vs_bulk_%': round(r[m+'_delta%'], 1), 'n_runs': r.n_runs})
    C = pd.DataFrame(recs)
    C['mean_match'] = (C.paper_mean - C.mine_mean).abs() <= 0.15
    C['CoV_match'] = (C.paper_CoV - C.mine_CoV).abs() <= 0.15
    return C

for ddof in (1, 0):
    c = pd.concat([compare('ALL', ddof), compare('MAX', ddof)])
    print(f'CoV ddof={ddof}: mean matches {c.mean_match.sum()}/{len(c)}, CoV matches {c.CoV_match.sum()}/{len(c)}')
ddof = 1 if True else 0
C = pd.concat([compare('ALL', ddof), compare('MAX', ddof)])
C.to_csv(os.path.join(out, 'tables3_4_reproduction_vs_paper.csv'), index=False)
print('\nMismatching cells (mean):')
print(C[~C.mean_match].to_string(index=False))

# ---------- bin-size sweep across the nine servers ----------
rows = []
for b in sorted(D.bin_size_ms.unique()):
    for sel in ['ALL', 'MAX']:
        T = table(b, [f'{sel}_NF', f'{sel}_CS', f'{sel}_CS-1G'], 1)
        for _, r in T.iterrows():
            nf, cs, g1 = r[f'{sel}_NF_delta%'], r[f'{sel}_CS_delta%'], r[f'{sel}_CS-1G_delta%']
            rows.append({'bin_ms': b, 'selection': sel, 'server': r.server, 'direction': r.direction,
                         'delta_CS': nf - cs, 'delta_CS_1G': cs - g1,
                         'spread_%_of_bulk': (max(r[f'{sel}_NF_mean'], r[f'{sel}_CS_mean'], r[f'{sel}_CS-1G_mean'])
                                              - min(r[f'{sel}_NF_mean'], r[f'{sel}_CS_mean'], r[f'{sel}_CS-1G_mean'])) / r.bulk * 100})
S = pd.DataFrame(rows)
S.to_csv(os.path.join(out, 'bin_size_across_servers.csv'), index=False)
print('\nMedian spread (% of bulk) by bin size, over 9 servers:')
print(S.groupby(['direction','selection','bin_ms'])['spread_%_of_bulk'].median().unstack().round(1).to_string())
print('\nCells with delta > 15% (of 36 delta values per direction x selection x bin):')
S['flag'] = (S.delta_CS.abs() > 15).astype(int) + (S.delta_CS_1G.abs() > 15).astype(int)
print(S.groupby(['direction','selection','bin_ms']).flag.sum().unstack().to_string())
