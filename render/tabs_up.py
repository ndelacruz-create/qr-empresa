import re
GRID = '<div style="margin-top: 44px; display: grid; grid-template-columns: 540px minmax(0, 1fr); column-gap: 56px; align-items: start">\n'
def tabs_up(d):
    """Computadora: las pestañas de «Todo lo que necesitas, cerca» pasan arriba, en una fila horizontal."""
    if 'data-tabs-top' in d: return d
    m = re.search(r'<div role="group" aria-label="Lugares cercanos por categoría" style="margin-top: 20px; display: grid; grid-template-columns: minmax\(0, 1fr\); gap: 6px">\n.*?</sc-for>\n</div>\n', d, re.S)
    assert m and d.count(GRID) == 1
    blk = m.group(0)
    blk = blk.replace('style="margin-top: 20px; display: grid; grid-template-columns: minmax(0, 1fr); gap: 6px">',
                      'data-tabs-top style="margin-top: 40px; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px">')
    blk = blk.replace('style="min-height: 50px; padding: 3px 18px; text-align: left; border:', 'style="min-height: 52px; padding: 3px 12px; text-align: center; border:')
    d = d.replace(m.group(0), '')
    return d.replace(GRID, blk + GRID.replace('margin-top: 44px', 'margin-top: 28px'))
if __name__ == '__main__':
    import sys
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(tabs_up(s)); print('ok', f)
