#!/usr/bin/env python3
"""Check that a working prototype tells the truth about itself.

Reads each prototype (made from templates/working-prototype.html) and reports what would mislead the person trying it: a control that the
facts don't mention, a fact with no control, a stand-in with no explanation, a missing "prototype" label, or anything that reaches outside
the page. The process it serves: docs/Working-Prototypes.md.

  python3 scripts/prototype-check.py specs/03-User-Experience/prototypes/*.html

It reads the file, and doesn't run it. A control that a script draws, or a canvas that reacts to touch, is invisible to it, and it can't
know whether a fact is true. So also open the prototype and try every control. Exit code: 0 nothing found, 1 problems found, 2 a file could
not be read or none was given.
"""
import json
import re
import sys
from html.parser import HTMLParser

WORDS = {"prototype": {"as-designed", "stand-in"}, "first_release": {"same", "different", "dimmed", "absent"}}
TEXT = ["name", "version", "date", "question", "runs_in", "first_release"]
CONTROLS = {"button", "input", "select", "textarea", "summary", "audio", "video"}
ROLES = {"button", "slider", "switch", "checkbox", "radio", "tab", "menuitem", "option", "link", "spinbutton", "textbox", "combobox"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
OUTSIDE = [
    (r"\b(fetch|importScripts|sendBeacon)\s*\(|\bimport\s*\(", "calls out to the network"),
    (r"\b(XMLHttpRequest|WebSocket|EventSource)\b", "calls out to the network"),
    (r"@import|url\(\s*['\"]?(https?:)?//", "loads a style, font or picture from another site"),
]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.open, self.parts, self.loose, self.outside = [], set(), [], []
        self.facts, self.title, self.label = None, "", ""
        self.code, self.viewport, self.shell = "", False, False

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        line = self.getpos()[0]
        if "data-part" in attrs:
            self.parts.add(attrs["data-part"] or "")
        if tag == "meta" and attrs.get("name") == "viewport":
            self.viewport = True
        if tag == "script" and attrs.get("id") == "prototype-shell":
            self.shell = True
        covered = {"data-part", "data-prototype-tool", "data-shell"}
        inside = covered & set(attrs) or any(covered & set(a) for _, a in self.open)
        control = (tag in CONTROLS or (tag == "a" and "href" in attrs) or attrs.get("role") in ROLES or "tabindex" in attrs
                   or "contenteditable" in attrs or any(name.startswith("on") for name in attrs))
        if control and not inside:
            self.loose.append(f"line {line}: <{tag}{' id=' + attrs['id'] if attrs.get('id') else ''}> is not part of anything in the facts")
        for name in ("src", "srcset", "poster", "action", "formaction", "data") + (() if tag == "a" else ("href", "xlink:href")):
            if re.match(r"\s*(https?:)?//", attrs.get(name) or ""):
                self.outside.append(f"line {line}: <{tag}> loads from or sends to another site")
        self.code += (attrs.get("style") or "") + "\n"
        if tag not in VOID:
            self.open.append((tag, attrs))

    def handle_startendtag(self, tag, pairs):
        self.handle_starttag(tag, pairs)
        if tag not in VOID:
            self.open.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.open) - 1, -1, -1):
            if self.open[i][0] == tag:
                del self.open[i:]
                return

    def handle_data(self, data):
        tag, attrs = self.open[-1] if self.open else ("", {})
        if tag == "script" and attrs.get("id") == "prototype-facts":
            self.facts = (self.facts or "") + data
        elif tag in ("script", "style"):
            self.code += data + "\n"
        elif tag == "title":
            self.title += data
        if tag not in ("script", "style") and any(a.get("id") == "prototype-bar" for _, a in self.open):
            self.label += data


def check_facts(facts, page):
    found = []
    for key in TEXT:
        if not str(facts.get(key) or "").strip():
            found.append(f'the facts have no "{key}"')
    status = facts.get("status")
    if status not in ("draft", "approved", "superseded"):
        found.append('"status" must be draft, approved or superseded')
    if status == "approved" and not facts.get("approval"):
        found.append('an approved prototype needs "approval": who said yes, when, and where it is recorded')
    if status == "superseded" and not facts.get("replaced_by"):
        found.append('a superseded prototype needs "replaced_by"')
    for key in ("parts", "pictures_only", "cannot_show", "try"):
        if not isinstance(facts.get(key), list):
            found.append(f'"{key}" must be a list')
        elif not facts[key] and key != "pictures_only":
            found.append(f'"{key}" is empty' + (": every prototype has something it can't show" if key == "cannot_show" else ""))
    named = set()
    for part in facts["parts"] if isinstance(facts.get("parts"), list) else []:
        if not isinstance(part, dict) or not part.get("id") or not part.get("name"):
            found.append("every part needs an id and a name")
            continue
        if part["id"] in named:
            found.append(f'part "{part["id"]}" is listed twice')
        named.add(part["id"])
        for key, allowed in WORDS.items():
            if part.get(key) not in allowed:
                found.append(f'part "{part["id"]}": "{key}" must be one of {", ".join(sorted(allowed))}')
        if (part.get("prototype") == "stand-in" or part.get("first_release") == "different") and not part.get("note"):
            found.append(f'part "{part["id"]}" is a stand-in or differs in the first release, and no note says how')
    found += [f'part "{i}" is in the facts but nowhere on the page' for i in sorted(named - page.parts)]
    found += [f'part "{i}" is on the page but not in the facts' for i in sorted(page.parts - named)]
    if re.search(r"<[^<>]+>", json.dumps(facts)):
        found.append("the facts still hold a <placeholder>")
    return found


def check(text):
    page = Page()
    page.feed(text)
    page.close()
    found = []
    if "prototype" not in page.title.lower():
        found.append('the title does not say "prototype"')
    if "prototype" not in page.label.lower():
        found.append("the label at the top is missing, so nothing says this is a prototype if the script fails")
    if not page.shell:
        found.append("the shell script is missing, so the switch and the facts are never shown")
    if not page.viewport:
        found.append("no viewport setting, so a phone shows a shrunken page")
    try:
        facts = json.loads(page.facts or "")
        found += check_facts(facts, page) if isinstance(facts, dict) else ["the prototype-facts block is not an object"]
    except ValueError as error:
        found.append(f"the prototype-facts block is missing or broken: {error}")
    found += page.loose + page.outside
    found += [f"the page {what}" for pattern, what in OUTSIDE if re.search(pattern, page.code)]
    return found


def main(paths):
    if not paths:
        print("no prototype was given to check", file=sys.stderr)
        return 2
    worst = 0
    for path in paths:
        try:
            with open(path, encoding="utf-8") as f:
                found = check(f.read())
        except (OSError, UnicodeDecodeError) as error:
            print(f"{path}: could not read it: {error}", file=sys.stderr)
            worst = 2
            continue
        print(f"{path}: " + (f"{len(found)} to fix" if found else "ok"))
        for line in found:
            print(f"  - {line}")
        worst = max(worst, 1 if found else 0)
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
