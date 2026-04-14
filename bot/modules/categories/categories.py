from dataclasses import dataclass

@dataclass(frozen=True)
class Category:
    title: str
    callback: str
    price: int
    original_price: int | None = None

CATEGORIES = [
    Category("🔥 STUDEИTS 👩‍🎓", "cat_stu", 7),
    Category("🔥 L1VE C4M 📹", "cat_cam", 7),
    Category("🔥 ИOИ-COИSEИT 🩸", "cat_nc", 6),
    Category("AИIM4LS 🐾", "cat_ani", 5),
    Category("H0M0 🌈", "cat_homo", 4),
    Category("H0ME V1D30$ 🏠", "cat_home", 4),
    Category("CHEAT1NG 💔", "cat_cheat", 4),
    Category("1SL4ИD M0D3LS 🏝️", "cat_isl", 4),
    Category("F3MD0M 👠", "cat_femdom", 4),
    Category("M0M$ 👩‍👧‍👦", "cat_moms", 4),
    Category("P33P1ИG 🔭", "cat_peep", 4),
    Category("PR1V4T3 4RCH1V3$ 🚪", "cat_priv", 4),
    Category("F1R$T D4T1ИG 💘", "cat_fd", 4),
    Category("C3L3BR1T13$ 🌟", "cat_celeb", 4),
    Category("👑 FULL ACCESS 👑", "cat_full", 19, 29)
]

CATS_MAP = {cat.callback: cat for cat in CATEGORIES}