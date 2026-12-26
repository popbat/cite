import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "change-me-to-random-string"

DB_PATH = "shop.db"

CATEGORIES = ["Ноутбук", "Смартфон", "Видеокарта", "Наушники",
              "Монитор", "Планшет", "Игровая консоль", "SSD-накопитель",
              "Телевизор", "Умные часы"]

SEED_PRODUCTS = [
    ("Apple MacBook Air 13 M3 16/512GB", 154990, "Ноутбук",
     "Лёгкий и мощный ноутбук на чипе M3.", "images/laptop.svg"),
    ("Xiaomi 14 256GB", 75990, "Смартфон",
     "Флагман с камерой Leica.", "images/phone.svg"),
    ("NVIDIA GeForce RTX 4070 Ti Super", 99740, "Видеокарта",
     "Мощная видеокарта для игр и работы.", "images/gpu.svg"),
    ("Sony WH-1000XM5", 34990, "Наушники",
     "Лучшее шумоподавление в классе.", "images/headphones.svg"),
    ("LG UltraGear 27GP850-B 27", 37040, "Монитор",
     "Игровой монитор 27\" 165 Гц.", "images/monitor.svg"),
    ("Dell UltraSharp U2723QE 27", 61740, "Монитор",
     "Профессиональный 4K-монитор.", "images/monitor.svg"),
    ("Samsung Galaxy Tab S9 128GB", 78740, "Планшет",
     "Планшет с AMOLED и стилусом.", "images/tablet.svg"),
    ("Sony PlayStation 5 Slim 1TB", 59990, "Игровая консоль",
     "Консоль нового поколения.", "images/console.svg"),
    ("Samsung Galaxy S24 Ultra 512GB", 128240, "Смартфон",
     "Флагман с S Pen.", "images/phone.svg"),
    ("Apple iPad Pro 11 M4 256GB", 114990, "Планшет",
     "Самый тонкий iPad с чипом M4.", "images/tablet.svg"),
    ("Samsung 990 PRO 2TB M.2", 23090, "SSD-накопитель",
     "Быстрый NVMe SSD.", "images/ssd.svg"),
    ("Lenovo ThinkPad X1 Carbon Gen 11", 199490, "Ноутбук",
     "Бизнес-ноутбук в углеродном корпусе.", "images/laptop.svg"),
    ("ASUS ROG Strix G16 G614", 169990, "Ноутбук",
     "Игровой ноутбук с RTX.", "images/laptop.svg"),
    ("LG OLED55C3RLA 55", 149990, "Телевизор",
     "OLED-телевизор 55\" 4K.", "images/tv.svg"),
    ("Apple Watch Series 9 45mm", 42740, "Умные часы",
     "Смарт-часы с ярким экраном.", "images/watch.svg"),
    ("Garmin Fenix 7 Pro Solar", 85490, "Умные часы",
     "Спортивные часы с солнечной батареей.", "images/watch.svg"),
    ("Apple iPhone 15 Pro 256GB", 113990, "Смартфон",
     "Титановый корпус и USB-C.", "images/phone.svg"),
    ("Apple AirPods Pro 2 USB-C", 26990, "Наушники",
     "Беспроводные наушники с ANC.", "images/headphones.svg"),
]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_specs(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS specs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            value TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
        )
    """)
    count = conn.execute("SELECT COUNT(*) AS c FROM specs").fetchone()["c"]
    if count > 0:
        return

    rows = []
    products = conn.execute("SELECT id, name FROM products").fetchall()
    for p in products:
        for spec_name, spec_value in SEED_SPECS.get(p["name"], []):
            rows.append((p["id"], spec_name, spec_value))
    if rows:
        conn.executemany(
            "INSERT INTO specs (product_id, name, value) VALUES (?, ?, ?)",
            rows
        )
    conn.commit()


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price INTEGER NOT NULL,
            category TEXT NOT NULL,
            description TEXT DEFAULT '',
            image TEXT DEFAULT 'images/default.svg'
        )
    """)
    cols = [r[1] for r in conn.execute("PRAGMA table_info(products)").fetchall()]
    if "image" not in cols:
        conn.execute("ALTER TABLE products ADD COLUMN image TEXT DEFAULT 'images/default.svg'")

    count = conn.execute("SELECT COUNT(*) AS c FROM products").fetchone()["c"]
    if count == 0:
        conn.executemany(
            "INSERT INTO products (name, price, category, description, image) "
            "VALUES (?, ?, ?, ?, ?)",
            SEED_PRODUCTS
        )
    conn.commit()
    init_specs(conn)
    conn.close()


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    cat = request.args.get("cat", "").strip()

    conn = get_db()
    sql = "SELECT * FROM products WHERE 1=1"
    params = []
    if q:
        sql += " AND name LIKE ?"
        params.append(f"%{q}%")
    if cat:
        sql += " AND category = ?"
        params.append(cat)
    sql += " ORDER BY id"
    products = conn.execute(sql, params).fetchall()
    conn.close()

    return render_template("index.html", products=products,
                           categories=CATEGORIES, q=q, cat=cat)


@app.route("/product/<int:pid>")
def product(pid):
    conn = get_db()
    p = conn.execute("SELECT * FROM products WHERE id = ?", (pid,)).fetchone()
    specs = conn.execute(
        "SELECT name, value FROM specs WHERE product_id = ? ORDER BY id", (pid,)
    ).fetchall()
    conn.close()
    if not p:
        return "Товар не найден", 404
    return render_template("product.html", product=p, specs=specs)


@app.route("/cart")
def cart():
    cart = session.get("cart", {})
    conn = get_db()
    items = []
    total = 0
    for pid, qty in cart.items():
        p = conn.execute("SELECT * FROM products WHERE id = ?", (int(pid),)).fetchone()
        if p:
            items.append({"product": p, "qty": qty, "sum": p["price"] * qty})
            total += p["price"] * qty
    conn.close()
    return render_template("cart.html", items=items, total=total)


@app.route("/cart/add/<int:pid>")
def cart_add(pid):
    cart = session.get("cart", {})
    cart[str(pid)] = cart.get(str(pid), 0) + 1
    session["cart"] = cart
    flash("Товар добавлен в корзину")
    return redirect(request.referrer or url_for("index"))


@app.route("/cart/remove/<int:pid>")
def cart_remove(pid):
    cart = session.get("cart", {})
    cart.pop(str(pid), None)
    session["cart"] = cart
    return redirect(url_for("cart"))


@app.route("/cart/clear")
def cart_clear():
    session.pop("cart", None)
    return redirect(url_for("cart"))


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        image = request.form.get("image", "images/default.svg").strip() or "images/default.svg"

        if not name or not price.isdigit() or not category:
            flash("Заполните имя, цену (число) и категорию")
            return redirect(url_for("admin"))

        conn = get_db()
        conn.execute(
            "INSERT INTO products (name, price, category, description, image) "
            "VALUES (?, ?, ?, ?, ?)",
            (name, int(price), category, description, image)
        )
        conn.commit()
        conn.close()
        flash("Товар добавлен")
        return redirect(url_for("index"))

    return render_template("admin.html", categories=CATEGORIES)


@app.context_processor
def inject_cart_count():
    cart = session.get("cart", {})
    return {"cart_count": sum(cart.values())}


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)