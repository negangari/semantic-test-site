# -*- coding: utf-8 -*-
"""از products.json صفحات HTML تولید می‌کند: index + یک صفحه به ازای هر محصول."""
import json, os, html

BASE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(BASE, "products.json"), encoding="utf-8"))
products = data["products"]

# قالب صفحه‌ی محصول — ساختار تمیز، محتوای اصلی در یک div مشخص
PRODUCT_TPL = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc_short}">
</head>
<body>
<nav><a href="/">خانه</a> / <a href="/">{category}</a></nav>
<main>
  <article class="product-content">
    <h1>{title}</h1>
    <p class="category">دسته‌بندی: {category}</p>
    <div class="description">{desc}</div>
  </article>
</main>
<footer>سایت تستی جستجوی معنایی</footer>
</body>
</html>
"""

# صفحه‌ی اصلی — فهرست همه‌ی محصولات با لینک
def make_index():
    items = []
    by_cat = {}
    for p in products:
        by_cat.setdefault(p["category"], []).append(p)
    for cat, prods in by_cat.items():
        items.append(f'<h2>{html.escape(cat)}</h2><ul>')
        for p in prods:
            items.append(
                f'<li><a href="/products/{p["id"]}.html">{html.escape(p["title"])}</a></li>'
            )
        items.append('</ul>')
    body = "\n".join(items)
    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>سایت تستی جستجوی معنایی</title>
</head>
<body>
<h1>محصولات تستی</h1>
<main>
{body}
</main>
</body>
</html>
"""

# تولید صفحات محصول
os.makedirs(os.path.join(BASE, "products"), exist_ok=True)
for p in products:
    out = PRODUCT_TPL.format(
        title=html.escape(p["title"]),
        desc=html.escape(p["desc"]),
        desc_short=html.escape(p["desc"][:100]),
        category=html.escape(p["category"]),
    )
    with open(os.path.join(BASE, "products", p["id"] + ".html"), "w", encoding="utf-8") as f:
        f.write(out)

# صفحه‌ی اصلی
with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(make_index())

print(f"✅ {len(products)} صفحه‌ی محصول + index ساخته شد")
print("محصولات:")
for p in products:
    print(f"  {p['id']}: {p['title']} ({p['category']})")
