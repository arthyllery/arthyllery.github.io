"""Split single-page guide into paginated docs. Run from repo: python docs/build-pages.py"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent
INDEX = DOCS / "index.monolith.html.bak"

ORDER = [
    ("que-es", "Qué es Pre Start", "que-es.html"),
    ("abrir", "Abrir la app", "abrir.html"),
    ("inicio", "Inicio", "inicio.html"),
    ("widget", "Añadir el widget", "widget.html"),
    ("fondos", "Fondos", "fondos.html"),
    ("calendario", "Calendario", "calendario.html"),
    ("detalle", "Detalle de una carrera", "detalle.html"),
    ("comunidad", "Comunidad", "comunidad.html"),
    ("clasificacion", "Clasificación", "clasificacion.html"),
    ("idioma", "Idioma y tema", "idioma.html"),
    ("notificaciones", "Notificaciones", "notificaciones.html"),
    ("sin-conexion", "Sin conexión", "sin-conexion.html"),
]

INTRO_LEAD = (
    "Cómo usar Pre Start: el contador de la siguiente carrera, el widget, los fondos, "
    "el calendario y la clasificación. Los nombres de botones son los de la app en español."
)

ICON_CHEV_LEFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'
ICON_CHEV_RIGHT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg>'
ICON_CHEV_DOWN = '<svg class="docs-menu-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
ICON_BACK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'


def load_monolith() -> str:
    monolith = DOCS / "index.html"
    if not INDEX.exists():
        INDEX.write_text(monolith.read_text(encoding="utf-8"), encoding="utf-8")
    return INDEX.read_text(encoding="utf-8")


def extract_sections(html: str) -> dict[str, str]:
    pattern = re.compile(r'<section id="([^"]+)">(.*?)</section>', re.S)
    return {sid: inner.strip() for sid, inner in pattern.findall(html)}


def nav_links(current_file: str) -> str:
    lines = [
        '    <aside class="docs-nav" aria-label="Secciones de la guía">',
        '      <div class="docs-nav-card">',
        '        <p class="docs-nav-title">Índice</p>',
        '        <ol class="docs-nav-list">',
    ]
    intro_cls = " is-active" if current_file == "index.html" else ""
    lines.append(
        f'          <li><a href="index.html" class="docs-nav-link{intro_cls}">'
        f'<span class="docs-nav-num">00</span><span>Introducción</span></a></li>'
    )
    for i, (sid, title, fname) in enumerate(ORDER, start=1):
        cls = " is-active" if fname == current_file else ""
        num = f"{i:02d}"
        lines.append(
            f'          <li><a href="{fname}" class="docs-nav-link{cls}">'
            f'<span class="docs-nav-num">{num}</span><span>{title}</span></a></li>'
        )
    lines.extend(["        </ol>", "      </div>", "    </aside>"])
    return "\n".join(lines)


def mobile_nav(current_file: str) -> str:
    lines = [
        '      <details class="docs-menu">',
        f'        <summary><span>En esta guía</span>{ICON_CHEV_DOWN}</summary>',
        "        <nav>",
    ]
    intro_cls = ' class="is-active"' if current_file == "index.html" else ""
    lines.append(f'          <a href="index.html"{intro_cls}>Introducción</a>')
    for sid, title, fname in ORDER:
        cls = ' class="is-active"' if fname == current_file else ""
        lines.append(f'          <a href="{fname}"{cls}>{title}</a>')
    lines.extend(["        </nav>", "      </details>"])
    return "\n".join(lines)


def pager_link(direction: str, href: str, label: str, title: str) -> str:
    icon = ICON_CHEV_LEFT if direction == "prev" else ICON_CHEV_RIGHT
    mod = "docs-pager__link--prev" if direction == "prev" else "docs-pager__link--next"
    return f"""<a class="docs-pager__link {mod}" href="{href}">
        <span class="docs-pager__icon-wrap">{icon}</span>
        <span class="docs-pager__text">
          <span class="docs-pager__label">{label}</span>
          <strong>{title}</strong>
        </span>
      </a>"""


def pager(idx: int) -> str:
    """idx: -1 intro, 0..len(ORDER)-1 for section pages."""
    prev_link = ""
    next_link = ""
    if idx >= 0:
        if idx > 0:
            p_title, p_file = ORDER[idx - 1][1], ORDER[idx - 1][2]
            prev_link = pager_link("prev", p_file, "Anterior", p_title)
        else:
            prev_link = pager_link("prev", "index.html", "Anterior", "Introducción")
        if idx < len(ORDER) - 1:
            n_title, n_file = ORDER[idx + 1][1], ORDER[idx + 1][2]
            next_link = pager_link("next", n_file, "Siguiente", n_title)
    else:
        n_title, n_file = ORDER[0][1], ORDER[0][2]
        next_link = pager_link("next", n_file, "Siguiente", n_title)

    return f"""
      <nav class="docs-pager" aria-label="Páginas de la guía">
        {prev_link}
        {next_link}
      </nav>""".strip()


def page_head(title: str, idx: int) -> str:
    if idx < 0:
        eyebrow = "Documentación · Introducción"
    else:
        eyebrow = f"Documentación · {idx + 1} de {len(ORDER)}"
    h1 = "Guía" if title == "Guía" else title
    return f"""      <header class="docs-page-head">
        <p class="docs-eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
      </header>"""


def page_shell(title: str, current_file: str, body_article: str, idx: int) -> str:
    doc_title = f"{title} — Guía Pre Start" if title != "Guía" else "Guía — Pre Start"
    head = page_head(title, idx)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <base href="/docs/" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="only light" />
  <meta name="theme-color" content="#fcfcfc" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#101010" media="(prefers-color-scheme: dark)" />
  <title>{doc_title}</title>
  <meta name="description" content="Guía de Pre Start: {title}." />
  <link rel="shortcut icon" href="/favicon (4).ico" type="image/x-icon">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v=5" />
  <link rel="stylesheet" href="/docs/docs.css?v=8" />
  <script>
    (function () {{
      try {{
        var theme = localStorage.getItem("prestart_theme");
        if (theme === "dark" || theme === "light") {{
          document.documentElement.setAttribute("data-theme", theme);
        }}
      }} catch (e) {{}}
    }})();
  </script>
</head>
<body class="docs-page">
  <header class="site-header">
    <div class="header-inner">
      <a href="/" class="logo" aria-label="PreStart inicio">PreStart</a>
      <div class="header-actions">
        <a class="header-back" href="/">Inicio</a>
        <button type="button" class="theme-toggle" id="themeToggle" aria-label="Cambiar tema">
          <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.5,14.0784C20.3003,14.7189 18.9301,15.0821 17.4751,15.0821C12.7491,15.0821 8.91792,11.2509 8.91792,6.52485C8.91792,5.06986 9.28105,3.69968 9.92163,2.5C5.66765,3.49698 2.5,7.31513 2.5,11.8731C2.5,17.1899 6.8101,21.5 12.1269,21.5C16.6849,21.5 20.503,18.3324 21.5,14.0784Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><path d="M17,12C17,14.7614 14.7614,17 12,17C9.23858,17 7,14.7614 7,12C7,9.23858 9.23858,7 12,7C14.7614,7 17,9.23858 17,12Z" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12,2V3.5M12,20.5V22M19.0708,19.0713L18.0101,18.0106M5.98926,5.98926L4.9286,4.9286M22,12H20.5M3.5,12H2M19.0713,4.92871L18.0106,5.98937M5.98975,18.0107L4.92909,19.0714" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
        </button>
      </div>
    </div>
  </header>

  <div class="docs-top">
    <a href="/">{ICON_BACK} Volver a la página</a>
  </div>

  <div class="docs-shell">
{nav_links(current_file)}
    <article class="docs-content">
{head}
{body_article}
      {pager(idx)}
    </article>
  </div>

  <script src="/script.js" defer></script>
  <script src="/docs/docs-nav.js" defer></script>
</body>
</html>
"""


def main() -> None:
    html = load_monolith()
    sections = extract_sections(html)

    intro_article = f"""      <p class="docs-lead">{INTRO_LEAD}</p>
{mobile_nav("index.html")}
      <p class="docs-intro-links">O elige un tema en el menú.</p>
      <div class="docs-start">
        <a href="{ORDER[0][2]}" class="docs-start-btn">Comenzar la guía {ICON_CHEV_RIGHT}</a>
      </div>"""
    (DOCS / "index.html").write_text(
        page_shell("Guía", "index.html", intro_article, -1),
        encoding="utf-8",
    )

    for i, (sid, title, fname) in enumerate(ORDER):
        inner = sections.get(sid, "")
        if not inner:
            raise SystemExit(f"Missing section: {sid}")
        inner = re.sub(r"^\s*<h2>.*?</h2>\s*", "", inner, count=1, flags=re.S)
        # h2 in section becomes redundant if we have h1 - keep h2 for structure
        article = f"""{mobile_nav(fname)}
      <section class="docs-section">
{inner}
      </section>"""
        (DOCS / fname).write_text(
            page_shell(title, fname, article, i),
            encoding="utf-8",
        )
        print("wrote", fname)

    print("done")


if __name__ == "__main__":
    main()