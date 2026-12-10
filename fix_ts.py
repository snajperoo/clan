import os

ROOT = r"C:\clan-site-v3"

def fix_file(path, old, new):
    full = os.path.join(ROOT, path)
    with open(full, "r", encoding="utf-8") as f:
        content = f.read()
    content = content.replace(old, new)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Fixed: {path}")

print("=== Fixing TypeScript errors ===\n")

# 1. tsconfig.json — добавить types: ["vite/client"]
tsconfig_path = os.path.join(ROOT, "tsconfig.json")
with open(tsconfig_path, "r", encoding="utf-8") as f:
    tsconfig = f.read()
tsconfig = tsconfig.replace(
    '"noUnusedParameters": false',
    '"noUnusedParameters": false,\n    "types": ["vite/client", "node"]'
)
with open(tsconfig_path, "w", encoding="utf-8") as f:
    f.write(tsconfig)
print("  Fixed: tsconfig.json")

# 2. src/lib/supabase.ts — добавить reference types
fix_file("src/lib/supabase.ts",
    "import { createClient } from '@supabase/supabase-js'",
    "/// <reference types=\"vite/client\" />\nimport { createClient } from '@supabase/supabase-js'"
)

# 3. src/utils/ui.ts — исправить sortField для TomSelect
fix_file("src/utils/ui.ts",
    "new TomSelect(el, { create: false, sortField: { field: 'text', direction: 'asc' }, maxItems: 1, dropdownDirection: direction })",
    "new TomSelect(el, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 1, dropdownDirection: direction })"
)

# 4. src/modules/compare.ts — исправить sortField и типы
fix_file("src/modules/compare.ts",
    "new TomSelect(select, { create: false, sortField: { field: 'text', direction: 'asc' }, maxItems: 4, plugins: ['remove_button'], onChange: () => renderComparison() })",
    "new TomSelect(select, { create: false, sortField: [{ field: 'text', direction: 'asc' }], maxItems: 4, plugins: ['remove_button'], onChange: () => renderComparison() })"
)

fix_file("src/modules/compare.ts",
    "new TomSelect(periodSelect, { create: false, onChange: () => renderComparison() })",
    "new TomSelect(periodSelect, { create: false, sortField: [{ field: 'text', direction: 'asc' }], onChange: () => renderComparison() })"
)

# Исправить сравнение типов в compare.ts
fix_file("src/modules/compare.ts",
    "const numVal = parseFloat(val) || 0\n        const isWinner = numVal === bestVal && players.filter(x => (parseFloat(x[stat.key as any]) || 0) === bestVal).length < players.length",
    "const numVal = parseFloat(String(val)) || 0\n        const isWinner = numVal === bestVal && players.filter(x => (parseFloat(String(x[stat.key as any])) || 0) === bestVal).length < players.length"
)

print("\n=== Done! ===")
print("Теперь выполни:")
print("  git add .")
print("  git commit -m 'fix TS errors'")
print("  git push")