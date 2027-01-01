from pathlib import Path
import re

root = Path(__file__).resolve().parent.parent
path = root / 'prezentacja_nasdaq100.tex'
source = path.read_text(encoding='utf-8')
assert source.count(r'\begin{frame}') == 29
assert r'\begin{thebibliography}' not in source

# Uwzględnienie brzmienia notatek z otwartego dokumentu.
source = source.replace('9. Twierdzenie 1. Spacer losowy', '9. Twierdzenie 2. Spacer losowy')
for number, title in enumerate([
    r'Kiedy można przyjąć \(r_t\approx R_t\)?',
    'Średnia, zmienność i kształt rozkładu',
    'Co sprawdzić w danych NASDAQ-100?',
    'Test ADF: hipoteza o pierwiastku jednostkowym',
    'Drzewo klasyfikacyjne i indeks Giniego',
    'Lemat 2. Wariancja średniej z drzew',
], 1):
    source = source.replace(r'\textbf{' + str(number) + '. ' + title, r'\textbf{Dodatek ' + str(number) + '. ' + title)

groups = [
    ['cont','breiman','chen','fpp','df','sd','cart'],
    ['hanley','sharpe','wilder','aaii','talib','fidelitymacd','sklearn'],
]
numbers = dict(re.findall(r'\\csname nr@(\w+)\\endcsname\{(\d+)\}', source))
slides = []
for index, keys in enumerate(groups,1):
    content = [
        '% Bibliografia zbiorcza na końcu prezentacji.',
        r'\begin{frame}[t]{Bibliografia ' + ('I' if index == 1 else 'II') + '}',
        r'\footnotesize',
        r'\setbeamertemplate{bibliography item}[text]',
        r'\begin{thebibliography}{99}',
        r'\setlength{\itemsep}{0.5ex}',
    ]
    for key in keys:
        content.append(r'\bibitem[' + numbers[key] + ']{zbiorcza-' + key + '}' + '\n' + r'\zrodlo{' + key + '}')
    content += [
        r'\end{thebibliography}',
        '',
        r'\note{',
        r'  \textbf{Bibliografia ' + ('I' if index == 1 else 'II') + r'}\par',
        '  Zbiorczy wykaz źródeł wykorzystanych w prezentacji.',
        '  Numery odpowiadają odsyłaczom przy definicjach, twierdzeniach i wzorach.',
        '}',
        r'\end{frame}',
    ]
    slides.append('\n'.join(content))

assert source.count(r'\end{document}') == 1
source = source.replace(r'\end{document}', '\n\n'.join(slides) + '\n\n' + r'\end{document}')
path.write_text(source,encoding='utf-8')
assert source.count(r'\begin{frame}') == 31
assert len(re.findall(r'\\bibitem\[\d+\]',source)) == 14
print('Dodano dwa końcowe slajdy z 14 pozycjami bibliografii.')
