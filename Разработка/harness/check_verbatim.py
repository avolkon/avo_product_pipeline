import re
src = open('harness/01_lesson_text_raw.md', encoding='utf-8').read()
orig = open('/workspace/new_project/lesson/lesson_text.md', encoding='utf-8').read()
print('копия урока идентична исходнику:', src == orig)
L = src.split('\n')
def sl(a,b): return '\n'.join(L[a-1:b])
tz = open('ТЗ.txt', encoding='utf-8').read()
body = tz.split('=== КОНЕЦ СЛУЖЕБНОЙ ШАПКИ ===\n\n',1)[1]
exp = sl(10,414) + '\n'
print('ТЗ совпадает побуквенно:', body == exp, len(body), len(exp))
if body != exp:
    import difflib; print('\n'.join(difflib.unified_diff(exp.split('\n'), body.split('\n'), lineterm='')))
kr = open('Критерии_оценки.txt', encoding='utf-8').read()
kbody = kr.split('=== КОНЕЦ СЛУЖЕБНОЙ ШАПКИ ===\n\n',1)[1]
parts = re.split(r'^=== БЛОК .*===\n\n', kbody, flags=re.M)[1:]
ranges = [(305,318),(320,330),(332,348),(352,380),(382,389),(416,431),(433,435)]
print('блоков:', len(parts))
ok = True
for (a,b), p in zip(ranges, parts):
    e = sl(a,b).rstrip('\n')
    same = p.rstrip('\n') == e
    ok &= same
    print(f'  строки {a}-{b}: совпадает {same}')
print('Критерии совпадают побуквенно:', ok)
print('фраза о пустых критериях есть:', '(На вкладке «Ревью» под заголовком «Критерии оценивания» содержимое не отображается.)' in kr)
z = open('Задание_на_разработку_avo_product_pipeline.md', encoding='utf-8').read()
td = open('Техдизайн_avo_product_pipeline.md', encoding='utf-8').read()
for name, t in [('задание', z), ('техдизайн', td)]:
    miss = [f'Т{i}' for i in range(1,31) if not re.search(rf'\| Т{i} \|', t)]
    print(name, 'нет кодов:', miss)
def norm(s): return s.replace('\u00a0',' ')
tzn = norm(tz)
bad=[]
for line in z.split('\n'):
    if line.startswith('| Т'):
        col = line.split('|')[2]
        for q in re.findall(r'«(.+?)»', col):
            for frag in re.split(r'…', q):
                frag = frag.strip()
                if len(frag) > 3 and norm(frag) not in tzn:
                    bad.append(frag)
print('цитаты задания, не найденные дословно в ТЗ:', bad)
cl = sl(352,380)
items = re.findall(r'^(\d+)\. ', cl, flags=re.M)
print('пунктов чек-листа:', len(items))
