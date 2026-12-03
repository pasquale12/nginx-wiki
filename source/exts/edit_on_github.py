"""
Sphinx extension to add ReadTheDocs-style "Edit on GitHub" links to the
sidebar.
Loosely based on https://github.com/astropy/astropy/pull/347
"""

import os
import warnings
from urllib.parse import quote


__licence__ = 'BSD (3 clause)'


def get_github_path(app, view, path):
    return '{project}/{view}/{branch}/source/{path}'.format(
        project=quote(app.config.edit_on_github_project, safe='/'),
        view=view,
        branch=quote(app.config.edit_on_github_branch, safe=''),
        path=quote(path.replace(os.sep, '/'), safe='/'))


def html_page_context(app, pagename, templatename, context, doctree):
    if templatename != 'page.html':
        return

    if not app.config.edit_on_github_project:
        warnings.warn("edit_on_github_project not specified")
        return

    path = os.path.relpath(doctree.get('source'), app.builder.srcdir)
    show_url = get_github_path(app, 'blob', path)
    edit_url = get_github_path(app, 'edit', path)

    context['show_on_github_path'] = show_url
    context['edit_on_github_path'] = edit_url


def setup(app):
    app.add_config_value('edit_on_github_project', '', True)
    app.add_config_value('edit_on_github_branch', 'master', True)
    app.connect('html-page-context', html_page_context)
