"""Leave pages with `draft: true` in their front matter out of the built site."""

from mkdocs.utils import meta


def on_files(files, config):
    for file in list(files.documentation_pages()):
        if meta.get_data(file.content_string)[1].get("draft") is True:
            files.remove(file)
    return files
