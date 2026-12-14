"""Keep the Italian edition limited to its translated pages.

The Spanish/English fallback remains enabled. Run immediately after the
mkdocs-static-i18n on_files event (priority -100).
"""
from mkdocs.plugins import event_priority


@event_priority(-110)
def on_files(files, config):
    plugin = config.plugins.get("i18n")
    if plugin is None:
        return files

    for file in list(files.documentation_pages()):
        if plugin.current_language == "it" and getattr(file, "locale", None) != "it":
            files.remove(file)
            continue

        # Avoid language-selector and sitemap links to Italian fallback pages.
        alternates = getattr(file, "alternates", {})
        italian = alternates.get("it")
        if italian is not None and getattr(italian, "locale", None) != "it":
            alternates.pop("it", None)

    if plugin.current_language == "it":
        plugin.i18n_files_per_language["it"] = files.documentation_pages()
    return files
