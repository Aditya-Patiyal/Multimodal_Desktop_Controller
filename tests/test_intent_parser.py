# Automated checks for core/intent_parser.py (fault report MDC-01).
# Run from the repo root: python -m pytest

import pytest

from core.intent_parser import IntentParser

parser = IntentParser()

# Phrases the old substring parser got wrong or did not recognise.
REPORTED = [
    ("unmute the sound", ("UNMUTE", None)),
    ("i commute to work", ("UNKNOWN", "i commute to work")),
    ("what's the immediate plan", ("UNKNOWN", "what's the immediate plan")),
    ("don't switch to coding", ("NO_ACTION", "don't switch to coding")),
    ("resume now", ("PLAY_PAUSE", "PLAY")),
    ("resume", ("PLAY_PAUSE", "PLAY")),
    ("stop", ("PLAY_PAUSE", "PAUSE")),
    ("next song", ("NEXT_TRACK", None)),
    ("decrease the volume", ("VOLUME_DOWN", None)),
    ("turn it up", ("VOLUME_UP", None)),
    ("open spotify", ("OPEN_APP", "spotify")),
]

# Commands that already worked must keep working.
PLAIN = [
    ("switch to coding mode", ("SWITCH_MODE", "CODING")),
    ("go to media", ("SWITCH_MODE", "MEDIA")),
    ("i want focus mode", ("SWITCH_MODE", "FOCUS")),
    ("open chrome please", ("OPEN_APP", "chrome")),
    ("open safari", ("OPEN_APP", "safari")),
    ("open vscode", ("OPEN_APP", "vscode")),
    ("increase volume", ("VOLUME_UP", None)),
    ("volume up", ("VOLUME_UP", None)),
    ("decrease volume", ("VOLUME_DOWN", None)),
    ("volume down", ("VOLUME_DOWN", None)),
    ("mute", ("MUTE", None)),
    ("mute the sound", ("MUTE", None)),
    ("play music", ("PLAY_PAUSE", "PLAY")),
    ("pause the system", ("PLAY_PAUSE", "PAUSE")),
]

# Other synonyms and negations named in the suggested fix.
EXTRA = [
    ("turn it down", ("VOLUME_DOWN", None)),
    ("turn up the volume", ("VOLUME_UP", None)),
    ("lower the volume", ("VOLUME_DOWN", None)),
    ("previous track", ("PREVIOUS_TRACK", None)),
    ("skip this one", ("NEXT_TRACK", None)),
    ("do not mute", ("NO_ACTION", "do not mute")),
    ("never open chrome", ("NO_ACTION", "never open chrome")),
    ("Don’t play anything", ("NO_ACTION", "don't play anything")),
    ("Open Spotify!", ("OPEN_APP", "spotify")),
    ("hello there", ("UNKNOWN", "hello there")),
]


@pytest.mark.parametrize("text,expected", REPORTED + PLAIN + EXTRA)
def test_parse(text, expected):
    assert parser.parse(text) == expected


def test_none_input():
    assert parser.parse(None) == (None, None)


@pytest.mark.parametrize(
    "text,expected_command",
    [
        ("unmute the sound", "muted false"),
        ("stop", 'to pause'),
        ("resume", 'to play'),
        ("next song", "next track"),
        ("previous song", "previous track"),
        ("open spotify", 'open -a "Spotify"'),
    ],
)
def test_router_runs_an_action_for_new_intents(monkeypatch, text, expected_command):
    # Every intent the parser returns has a router branch; nothing is executed.
    from actions import system_actions
    from core.command_router import CommandRouter

    ran = []
    monkeypatch.setattr(system_actions.os, "system", ran.append)
    CommandRouter(None, None).handle(*parser.parse(text))
    assert len(ran) == 1 and expected_command in ran[0]
