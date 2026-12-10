import re

html_path = r"C:\clan-site-v3\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

print("=== Поиск вложенных комментариев ===\n")

# Находим все комментарии
comments = list(re.finditer(r'<!--.*?-->', html, re.DOTALL))
print(f"Найдено комментариев: {len(comments)}")

# Проверяем вложенность
nested_found = False
for i, comment in enumerate(comments):
    content = comment.group()
    # Проверяем, есть ли внутри этого комментария другой комментарий
    inner_comments = list(re.finditer(r'<!--', content[4:-3]))
    if inner_comments:
        print(f"\n❌ Вложенный комментарий найден на позиции {comment.start()}:")
        print(f"   {content[:100]}...")
        nested_found = True
        
        # Исправляем: заменяем внутренний комментарий на обычный текст
        fixed_content = content.replace('<!--', '[COMMENT_START]').replace('-->', '[COMMENT_END]')
        html = html[:comment.start()] + fixed_content + html[comment.end():]

if not nested_found:
    print("✓ Вложенных комментариев не найдено")
    
    # Проверяем, есть ли проблема с дублирующимся блоком tab-profile
    if html.count('id="tab-profile"') > 1:
        print(f"\n⚠️ Найдено {html.count('id=\"tab-profile\"')} блоков tab-profile!")
        print("Удаляем дубликаты...")
        
        # Находим все вхождения
        positions = [m.start() for m in re.finditer(r'id="tab-profile"', html)]
        
        # Оставляем только первое, остальные помечаем как удалённые
        for pos in positions[1:]:
            # Находим начало div с этим id
            div_start = html.rfind('<div', 0, pos)
            # Находим конец этого div (считаем вложенные div)
            depth = 0
            end_pos = div_start
            for i in range(div_start, len(html)):
                if html[i:i+5] == '<div ':
                    depth += 1
                elif html[i:i+6] == '</div>':
                    depth -= 1
                    if depth == 0:
                        end_pos = i + 6
                        break
            
            # Заменяем на закомментированный блок
            html = html[:div_start] + '<!-- REMOVED: ' + html[div_start:end_pos] + ' -->' + html[end_pos:]
        
        print("✓ Дубликаты удалены")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

print("\n=== ГОТОВО! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: nested HTML comments'")
print("  git push")