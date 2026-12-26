import os

IMAGES = {
    "laptop": ("Ноутбук", "#6ea8fe", "#a78bfa", """
  <rect x='70' y='60' width='260' height='160' rx='14' fill='url(#g)' opacity='.9'/>
  <rect x='90' y='80' width='220' height='120' rx='8' fill='#0b1020' opacity='.75'/>
  <rect x='40' y='225' width='320' height='16' rx='8' fill='#1c2748'/>"""),
    "phone": ("Смартфон", "#34d399", "#6ea8fe", """
  <rect x='145' y='30' width='110' height='220' rx='22' fill='url(#g)'/>
  <rect x='155' y='48' width='90' height='184' rx='12' fill='#0b1020' opacity='.75'/>
  <circle cx='200' cy='243' r='6' fill='#0b1020' opacity='.8'/>"""),
    "gpu": ("Видеокарта", "#f87171", "#a78bfa", """
  <rect x='50' y='80' width='300' height='140' rx='16' fill='url(#g)'/>
  <circle cx='120' cy='150' r='34' fill='#0b1020' opacity='.75'/>
  <circle cx='200' cy='150' r='34' fill='#0b1020' opacity='.75'/>
  <circle cx='280' cy='150' r='34' fill='#0b1020' opacity='.75'/>"""),
    "headphones": ("Наушники", "#fbbf24", "#f87171", """
  <path d='M110 170 Q200 60 290 170' fill='none' stroke='url(#g)' stroke-width='18' stroke-linecap='round'/>
  <rect x='85' y='160' width='46' height='80' rx='20' fill='url(#g)'/>
  <rect x='269' y='160' width='46' height='80' rx='20' fill='url(#g)'/>"""),
    "monitor": ("Монитор", "#38bdf8", "#818cf8", """
  <rect x='60' y='60' width='280' height='170' rx='14' fill='url(#g)'/>
  <rect x='78' y='78' width='244' height='134' rx='8' fill='#0b1020' opacity='.75'/>
  <rect x='180' y='230' width='40' height='26' fill='#1c2748'/>
  <rect x='130' y='254' width='140' height='12' rx='6' fill='#1c2748'/>"""),
    "tablet": ("Планшет", "#a78bfa", "#34d399", """
  <rect x='95' y='45' width='210' height='200' rx='18' fill='url(#g)'/>
  <rect x='110' y='63' width='180' height='164' rx='10' fill='#0b1020' opacity='.75'/>"""),
    "console": ("Игровая консоль", "#818cf8", "#f472b6", """
  <rect x='80' y='80' width='240' height='140' rx='20' fill='url(#g)'/>
  <rect x='110' y='110' width='80' height='14' rx='7' fill='#0b1020' opacity='.7'/>
  <circle cx='270' cy='130' r='10' fill='#0b1020' opacity='.7'/>
  <circle cx='240' cy='150' r='10' fill='#0b1020' opacity='.7'/>"""),
    "ssd": ("SSD-накопитель", "#22d3ee", "#6366f1", """
  <rect x='120' y='60' width='160' height='180' rx='14' fill='url(#g)'/>
  <rect x='150' y='90' width='100' height='120' rx='8' fill='#0b1020' opacity='.75'/>
  <circle cx='200' cy='150' r='26' fill='#fff' opacity='.15'/>"""),
    "tv": ("Телевизор", "#f472b6", "#fbbf24", """
  <rect x='40' y='50' width='320' height='180' rx='14' fill='url(#g)'/>
  <rect x='58' y='68' width='284' height='144' rx='8' fill='#0b1020' opacity='.75'/>"""),
    "watch": ("Умные часы", "#fbbf24", "#34d399", """
  <rect x='175' y='40' width='50' height='50' rx='12' fill='#1c2748'/>
  <rect x='155' y='85' width='90' height='110' rx='22' fill='url(#g)'/>
  <rect x='168' y='100' width='64' height='80' rx='12' fill='#0b1020' opacity='.75'/>
  <rect x='175' y='190' width='50' height='50' rx='12' fill='#1c2748'/>"""),
    "default": ("Товар", "#6ea8fe", "#a78bfa", """
  <rect x='70' y='70' width='260' height='160' rx='16' fill='url(#g)' opacity='.85'/>"""),
}


def make_svg(title, c1, c2, body):
    return f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 300'>
  <defs>
    <linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>
      <stop offset='0' stop-color='{c1}'/>
      <stop offset='1' stop-color='{c2}'/>
    </linearGradient>
  </defs>
  <rect width='400' height='300' fill='#0f1730'/>
{body}
  <text x='200' y='278' text-anchor='middle' fill='#9aa6c4'
        font-family='Segoe UI, Arial' font-size='18'>{title}</text>
</svg>
"""


def main():
    out_dir = os.path.join(os.path.dirname(__file__), "static", "images")
    os.makedirs(out_dir, exist_ok=True)
    for key, (title, c1, c2, body) in IMAGES.items():
        path = os.path.join(out_dir, f"{key}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(make_svg(title, c1, c2, body))
        print("created", path)
    print("Готово:", len(IMAGES), "файлов")


if __name__ == "__main__":
    main()