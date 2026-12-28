# Keeping the Spanish site current
Do this after changing any English file (editions, latest.json, bills, calendar, sides, reporters, investigations, health), before the commit.

1. `python3 tools/es.py todo /tmp/todo.json` lists the English text that has no Spanish yet.
2. Translate each piece into plain, everyday Spanish for families in Texas. Use "usted". Write /tmp/done.json as {"exact English text": "Spanish text"}.
   - Keep names, numbers, dates and dollar amounts exact. $1 billion is $1,000 millones. $1 trillion is $1 billón.
   - Keep who said it, and words such as "about", "may" and "says".
   - Keep legal status exact: accused = acusado, convicted = condenado, pleaded guilty = se declaró culpable, sued = demandado.
   - A bill that is not law yet is a "proyecto de ley", never a "ley".
   - Keep bill numbers, news outlet names and the titles of films and videos in English.
3. A separate checker compares every new Spanish piece with its English for meaning, names, numbers, legal status and attribution. Fix what it finds.
4. `python3 tools/es.py build /tmp/done.json`. Fix anything it prints as CHECK NUMBERS.
5. If nothing needed translating, still run `python3 tools/es.py build`. Without it, changed entries show in English.
6. The build also makes one page per story, bill, investigation and health topic for search engines. Commit everything it changed: es/, story/, bill/, investigation/, health/, all/, sitemap.xml, feed.xml and robots.txt (`git add -A` is fine). Copy only the es/ data files to the app copy, not the pages (es/noticia, es/proyecto, es/investigacion, es/salud, es/todo).

If the Spanish cannot be checked in time, leave it out. The page then shows that story in English with a short note.
New topic, verdict or status words go in es/es.js as one "English|Spanish" line.
Never edit files in es/ by hand, except es/es.js.
