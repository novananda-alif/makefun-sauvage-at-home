title = 'Sauvage-inspired DIY perfume (10 ml, 15% concentrate)'
concentrate = 'Concentrate: bergamot oil 0.45 ml, Sichuan pepper oil 0.15 ml, lavender oil 0.30 ml, geranium oil 0.15 ml, elemi oil 0.15 ml, patchouli oil 0.15 ml, cedarwood oil 0.15 ml.'
method = "Mix oils in amber glass, rest 24 hours, add perfumer's alcohol to 10 ml, shake, macerate 14 days in darkness, shake daily for 3 days, then rest 48 hours before use."
safety = 'Safety: patch test, avoid eyes and broken skin, keep from flame, do not ingest, check IFRA limits for each oil.'
text = '\n'.join([title, concentrate, method, safety])
print(text)
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(text)
