package com.jaisal.lesson;

import java.util.Map;

/** TUNING KNOBS (D393) — ONE place, both languages must agree.
 *  Python mirror: utilities/lesson_ledger.py KNOBS. Parity tests:
 *  src/test/.../LedgerServiceTest.java keep the two honest.
 *  Author's numbers: verse 30d / hadith 45d / story 60d / calendar 21d exact-repeat;
 *  same-surah OVERLAP allowed only after 14d (his 7:25-28 -> 7:23-27 case). */
public final class Knobs {
    public static final Map<String, Integer> MIN_INTERVAL_DAYS = Map.of(
            "verse", 30,
            "hadith", 45,
            "story", 60,
            "calendar", 21);
    public static final int OVERLAP_MIN_DAYS = 14;
    public static final int CONTEXT_REPEAT_DAYS = 7;
    public static final double CONTEXT_PENALTY = 1.0;
    public static final double SURAH_SOFT_PENALTY = 0.5;
    public static final int TOP_N = 5;
    public static final double TAG_HIT_WEIGHT = 2.0;

    private Knobs() {
    }
}
