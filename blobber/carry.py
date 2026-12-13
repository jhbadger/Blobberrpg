"""Bringing a party from one game's saves to the next game (IMPORT = (id,
title) in the game that follows)."""

import json
import os
import time


def old_saves(g, done='', where=None):
    """The saved games of the game this one follows, newest first:
    [(who, when, data)].  done is added to who if that game was won."""
    from . import home_dir
    imp = getattr(g.d, 'IMPORT', None)
    if not imp:
        return []
    where = where or home_dir()
    paths = [os.path.join(where, '.%s.json' % imp[0])] + \
        [os.path.join(where, '.%s-%d.json' % (imp[0], n))
         for n in range(1, g.SLOTS + 1)]
    out = []
    for path in paths:
        try:
            with open(path) as f:
                d = json.load(f)
            names = [c['name'] for c in d['party']]
            lv = max(c['level'] for c in d['party'])
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if not names:
            continue
        when = d.get('saved_at', 0)
        label = '%s%s, level %d%s' % (
            ', '.join(names[:3]), '...' if len(names) > 3 else '', lv,
            done if d.get('won') else '')
        out.append((when, label, time.strftime(
            '%d %b %H:%M', time.localtime(when)), d))
    out.sort(key=lambda t: -t[0])
    return [(label, when, d) for _, label, when, d in out]
