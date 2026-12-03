# Copyright (c) 2015, Nginx Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this
#    list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
# ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
# WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
# ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
# (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
# ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
# (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
# SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
# The views and conclusions contained in the software and documentation are those
# of the authors and should not be interpreted as representing official policies,
# either expressed or implied, of the Nginx Inc.

import re
from pathlib import Path

from docutils import utils
from docutils.nodes import emphasis,reference,Text,raw
from docutils.parsers.rst.roles import set_classes

from sphinx.util.nodes import split_explicit_title
from sphinx.util import logging

logger = logging.getLogger(__name__)


def icon_role(role, rawtext, text, lineno, inliner, options={}, content=[]):

    out = '<span class="icon-holder">'
    if not re.fullmatch(r'[A-Za-z0-9_-]+', text):
        message = inliner.reporter.error('Invalid icon name', line=lineno)
        return [inliner.problematic(rawtext, rawtext, message)], [message]
    icon_dir = (Path(__file__).resolve().parent / 'icons').resolve()
    icon_path = (icon_dir / (text + '.svg')).resolve()
    if icon_path.parent != icon_dir or not icon_path.is_file():
        message = inliner.reporter.error('Unknown icon', line=lineno)
        return [inliner.problematic(rawtext, rawtext, message)], [message]
    with icon_path.open(encoding='utf-8') as svg:
        out = out + svg.read() + "</span>"
        node = raw('', text=out, format='html')
    return [node], []

def github_role(role, rawtext, text, lineno, inliner, options={}, content=[]):

    out = '<span class="icon-holder">'
    text = utils.unescape(text)
    has_explicit_title, title, part = split_explicit_title(text)
    with open("source/exts/icons/github.svg", "r") as svg:
        out = out + svg.read() + "</span>"
        node = raw('', text=out, format='html')
    set_classes(options)
    if not has_explicit_title:
        node = reference(rawtext, text, refuri="https://github.com/"+text, **options)
    else:
        node = reference(title, title, refuri="https://github.com/"+part, **options)
    node.insert(0, raw('', text=out, format='html'))

    return [node], []

def bitbucket_role(role, rawtext, text, lineno, inliner, options={}, content=[]):

    out = '<span class="icon-holder">'
    text = utils.unescape(text)
    has_explicit_title, title, part = split_explicit_title(text)
    with open("source/exts/icons/bitbucket.svg", "r") as svg:
        out = out + svg.read() + "</span>"
        node = raw('', text=out, format='html')
    set_classes(options)
    if not has_explicit_title:
        node = reference(rawtext, text, refuri="https://bitbucket.org/"+text, **options)
    else:
        node = reference(title, title, refuri="https://bitbucket.org/"+part, **options)
    node.insert(0, raw('', text=out, format='html'))

    return [node], []

def setup(app): # pragma: no cover
    logger.info('Adding the font awesome icon role')
    app.add_role('icon', icon_role)
    logger.info('Adding the font awesome github role')
    app.add_role('github', github_role)
    logger.info('Adding the font awesome bitbucket role')
    app.add_role('bitbucket', bitbucket_role)

    return
