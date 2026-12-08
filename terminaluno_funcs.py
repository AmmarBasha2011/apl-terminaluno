"""مولّد تلقائياً — مكتبة terminaluno لـ APL.

مكتبة terminalUno للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية terminalUno، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TERMINALUNO_FUNCS = {
    "تيرمينال_ونو_ونو_ابلي_كارد_يفيكت": "terminalUno.uno.apply_card_effect",
    "تيرمينال_ونو_ونو_بلير": "terminalUno.uno.Player",
    "تيرمينال_ونو_ونو_بلير_أضف_كارد": "terminalUno.uno.Player.add_card",
    "تيرمينال_ونو_ونو_بلير_احذف_كارد": "terminalUno.uno.Player.remove_card",
    "تيرمينال_ونو_ونو_تشيك_اند_ريفريش_ديك": "terminalUno.uno.check_and_refresh_deck",
    "تيرمينال_ونو_ونو_جلب_بلير_كارد_تشويك": "terminalUno.uno.get_player_card_choice",
    "تيرمينال_ونو_ونو_ديسبلي_بلير_هاند": "terminalUno.uno.display_player_hand",
    "تيرمينال_ونو_ونو_ديسبلي_جام_حالة": "terminalUno.uno.display_game_state",
    "تيرمينال_ونو_ونو_ديك": "terminalUno.uno.Deck",
    "تيرمينال_ونو_ونو_ديك_دراو": "terminalUno.uno.Deck.draw",
    "تيرمينال_ونو_ونو_ديك_شوفل": "terminalUno.uno.Deck.shuffle",
    "تيرمينال_ونو_ونو_ديك_ينيتياليز": "terminalUno.uno.Deck.initialize",
    "تيرمينال_ونو_ونو_كارد": "terminalUno.uno.Card",
    "تيرمينال_ونو_ونو_كولور": "terminalUno.uno.Color",
    "تيرمينال_ونو_ونو_مين_جام": "terminalUno.uno.main_game",
    "تيرمينال_ونو_ونو_نوع": "terminalUno.uno.Type",
    "تيرمينال_ونو_ونو_هاندل_بلير_تورن": "terminalUno.uno.handle_player_turn",
    "تيرمينال_ونو_ونو_هل_فاليد_بلي": "terminalUno.uno.is_valid_play",
    "تيرمينال_ونو_ونو_ينيتياليز_بليرس": "terminalUno.uno.initialize_players",
    "تيرمينال_ونو_ونو_ينيتياليز_ديك_اند_تجاهل_بيل": "terminalUno.uno.initialize_deck_and_discard_pile",
}

TERMINALUNO_CONSTS = {
}

IMPORT_MODULES = ['terminalUno', 'terminalUno.uno']
IMPORT_CHECK = r"(?<![\w.])(?:terminalUno)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TERMINALUNO_HELP = [
    "# terminaluno - مكتبة terminalUno للغة APL",
]

_TERMINALUNO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _terminaluno_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TERMINALUNO_CONSTS:
        return TERMINALUNO_CONSTS[word]
    if word in TERMINALUNO_FUNCS:
        return TERMINALUNO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TERMINALUNO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TERMINALUNO_TOKEN.sub(_terminaluno_replace, text)
