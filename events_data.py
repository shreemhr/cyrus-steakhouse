# Events for the website. Add / edit events here, then run: python3 build.py
# date = ISO (YYYY-MM-DD). start/end = 24h "HH:MM". Past/Present/Upcoming tabs are worked out automatically from the date.

VENUE = "KLEO Restaurant & Pool Garden, inside Hotel Indigo Irving Las Colinas"
ADDRESS = "455 E John W Carpenter Fwy, Irving, TX 75063"

EVENTS = [
    {
        "slug": "tuesday-music-night-quentin-moore",
        "title": "Tuesday Music Night",
        "sub": "featuring Quentin Moore",
        "tag": "Live Music",
        "date": "2026-12-22",
        "start": "18:00", "end": "21:00",
        "time_label": "6:00 PM to 9:00 PM",
        "img": "event-quentin-moore",
        "alt": "Tuesday Music Night poster featuring Quentin Moore",
        "tagline": "Live music and dinner the week of the holidays.",
        "facts": [("cal", "Date", "Tuesday, December 22, 2026"), ("clock", "Time", "6:00 PM to 9:00 PM"),
                  ("note", "Performing", "Quentin Moore, guitar and vocals"), ("ticket", "Entry", "Free")],
        "body": ["Tuesday Music Night is our weekly live music series at KLEO. The full dinner and bar menu is available throughout the evening, and entry is free. Tables fill early, so reservations are recommended."],
    },
    {
        "slug": "countdown-to-midnight-new-years-trivia",
        "title": "Countdown to Midnight",
        "sub": "New Year’s Trivia",
        "tag": "Trivia Night",
        "date": "2026-12-30",
        "start": "18:00", "end": "",
        "time_label": "6:00 PM",
        "img": "event-countdown-midnight",
        "alt": "Countdown to Midnight New Year’s Trivia poster",
        "tagline": "The last trivia night of the year, and a fitting way to see it out.",
        "facts": [("cal", "Date", "Wednesday, December 30, 2026"), ("clock", "Time", "6:00 PM"),
                  ("note", "Theme", "New Year customs worldwide, the year in pop culture, and the music that still fills a room"),
                  ("list", "Format", "Play as a team or join one when you arrive"), ("ticket", "Entry", "Free")],
        "body": ["Our Wednesday trivia series closes out the year here. Full dinner and bar menu all evening, and reservations are worth making."],
    },
    {
        "slug": "tuesday-music-night-joshua-stone",
        "title": "Tuesday Music Night",
        "sub": "featuring Joshua Stone",
        "tag": "Live Music",
        "date": "2026-12-29",
        "start": "18:00", "end": "21:00",
        "time_label": "6:00 PM to 9:00 PM",
        "img": "event-joshua-stone",
        "alt": "Tuesday Music Night poster featuring Joshua Stone",
        "tagline": "The last Tuesday of the year, with live music until nine.",
        "facts": [("cal", "Date", "Tuesday, December 29, 2026"), ("clock", "Time", "6:00 PM to 9:00 PM"),
                  ("note", "Performing", "Joshua Stone, guitar and vocals"), ("ticket", "Entry", "Free")],
        "body": ["Tuesday Music Night is our weekly live music series at KLEO. The full dinner and bar menu is available throughout the evening, and entry is free. Tables fill early, so reservations are recommended."],
    },
]
EVENTS.sort(key=lambda e: e["date"])
