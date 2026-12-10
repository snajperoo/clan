import re

html_path = r"C:\clan-site-v3\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

print("=== Очистка остатков комментариев ===\n")

# 1. Удаляем все блоки [COMMENT_START]...[COMMENT_END]
pattern1 = r'\[COMMENT_START\].*?\[COMMENT_END\]'
matches1 = list(re.finditer(pattern1, html, re.DOTALL))
print(f"Найдено блоков [COMMENT_START]...[COMMENT_END]: {len(matches1)}")
html = re.sub(pattern1, '', html, flags=re.DOTALL)

# 2. Удаляем текст "Добавить сюда остальные вкладки..."
pattern2 = r'Добавить сюда остальные вкладки из старого index\.html:.*?Просто скопируй содержимое каждого'
matches2 = list(re.finditer(pattern2, html, re.DOTALL))
print(f"Найдено инструкций 'Добавить сюда...': {len(matches2)}")
html = re.sub(pattern2, '', html, flags=re.DOTALL)

# 3. Удаляем текст "из старого index.html и вставь сюда..."
pattern3 = r'из старого index\.html и вставь сюда, убрав старые табы сверху.*?-->'
matches3 = list(re.finditer(pattern3, html, re.DOTALL))
print(f"Найдено инструкций 'из старого index.html...': {len(matches3)}")
html = re.sub(pattern3, '', html, flags=re.DOTALL)

# 4. Удаляем любые оставшиеся HTML-комментарии (но не вложенные)
pattern4 = r'<!--.*?-->'
matches4 = list(re.finditer(pattern4, html, re.DOTALL))
print(f"Найдено обычных комментариев: {len(matches4)}")
# Оставляем только комментарии, которые не содержат вложенных
for match in matches4:
    content = match.group()
    if '<!--' not in content[4:-3]:  # Нет вложенных комментариев
        pass  # Оставляем
    else:
        html = html.replace(content, '')

# 5. Удаляем лишние переносы строк (более 3 подряд)
html = re.sub(r'\n{4,}', '\n\n\n', html)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\n✓ Очистка завершена")
print("\nВыполни:")
print("  git add .")
print("  git commit -m 'cleanup: remove comment artifacts'")
print("  git push")