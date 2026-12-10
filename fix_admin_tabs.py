import os

ROOT = r"C:\clan-site-v3"

# 1. Исправить CSS — добавить переопределение для вкладок
css_path = os.path.join(ROOT, "src/style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

old = """/* ADMIN */
.admin-only { display: none !important; }
body.is-admin .admin-only { display: flex !important; }"""

new = """/* ADMIN */
.admin-only { display: none !important; }
body.is-admin .admin-only { display: flex !important; }
/* Переопределение для вкладок — они должны скрываться/показываться по классу active */
body.is-admin .tab-content.admin-only { display: none !important; }
body.is-admin .tab-content.admin-only.active { display: block !important; }"""

if old in css:
    css = css.replace(old, new)
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("Fixed: src/style.css")
else:
    print("CSS pattern not found, trying alternative...")
    # Если блок другой — добавим в конец
    css += "\n\n/* FIX: admin tabs */\nbody.is-admin .tab-content.admin-only { display: none !important; }\nbody.is-admin .tab-content.admin-only.active { display: block !important; }\n"
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    print("Appended fix to src/style.css")

# 2. Исправить auth.ts — после входа вызвать renderPlayerList
auth_path = os.path.join(ROOT, "src/modules/auth.ts")
with open(auth_path, "r", encoding="utf-8") as f:
    auth = f.read()

old_auth = """    loadAllData()
    showToast('Вход выполнен', 'info')"""

new_auth = """    loadAllData().then(async () => {
      const profile = await import('./profile')
      profile.renderPlayerList()
      profile.fillPlayerSelects()
    })
    showToast('Вход выполнен', 'info')"""

if old_auth in auth:
    auth = auth.replace(old_auth, new_auth)
    with open(auth_path, "w", encoding="utf-8") as f:
        f.write(auth)
    print("Fixed: src/modules/auth.ts")
else:
    print("Auth pattern not found, skipping")

print("\n=== Done! ===")
print("Выполни:")
print("  git add .")
print("  git commit -m 'fix: admin tabs CSS conflict'")
print("  git push")