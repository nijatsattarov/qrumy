"""Texts of the public SEO pages in Russian, Turkish, German and Hindi.

English and Azerbaijani live next to the page definitions (``seo_tools``, ``seo_products``).
Each language is written for its own searches, not translated word for word.
"""


def page(title, description, h1, intro, steps, uses, example, faq, link_label, **extra):
    return {"title": title, "description": description, "h1": h1, "intro": intro,
            "steps": steps, "uses": uses, "example": example, "faq": faq,
            "link_label": link_label, **extra}


def product(title, description, h1, intro, benefits, steps, uses, faq, link_label,
            screen_alt):
    return page(title, description, h1, intro, steps, uses, "", faq, link_label,
                benefits=benefits, screen_alt=screen_alt)
