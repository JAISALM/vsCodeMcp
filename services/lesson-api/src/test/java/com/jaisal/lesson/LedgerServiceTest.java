package com.jaisal.lesson;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** Parity tests (D393) — the SAME expectations as the Python self-test
 *  (utilities/lesson_ledger.py --selftest), incl. the author's exact overlap
 *  case: explained 7:25-28 -> 7:23-27 later OK only if >= 14 days. */
class LedgerServiceTest {

    @TempDir
    Path tmp;

    ObjectMapper om;
    Ledger ledger;
    LedgerService svc;
    Candidate v2286, v72327, v72528, v715, h1;
    LocalDate today;

    @BeforeEach
    void setup() throws Exception {
        om = Ledger.lessonMapper();
        Path ledgerPath = tmp.resolve("ledger.jsonl");
        Path corpusPath = tmp.resolve("corpus.json");

        Episode seed = new Episode();
        seed.date = "2026-11-25";
        seed.type = "hadith";
        seed.ref = "bukhari:1";
        seed.source = "SAHIH AL-BUKHARI 1";
        seed.context = "launch";
        seed.title = "Ubu al-Amal (launch)";
        seed.file = "data/daily/2026-11-25/day1_ubu_al_amal.mp4";
        seed.status = "produced";
        ledger = new Ledger(ledgerPath, om);
        ledger.append(seed);

        String corpus = """
        [
          {"id":"t_2_286","type":"verse","ref":"2:286","surah":"2","ayah_from":286,"ayah_to":286,"source":"test","tags":["hardship","comfort"]},
          {"id":"t_7_23_27","type":"verse","ref":"7:23-27","surah":"7","ayah_from":23,"ayah_to":27,"source":"test","tags":["hardship"]},
          {"id":"t_7_25_28","type":"verse","ref":"7:25-28","surah":"7","ayah_from":25,"ayah_to":28,"source":"test","tags":["hardship"]},
          {"id":"t_7_1_5","type":"verse","ref":"7:1-5","surah":"7","ayah_from":1,"ayah_to":5,"source":"test","tags":["hope"]},
          {"id":"t_94_5_8","type":"verse","ref":"94:5-8","surah":"94","ayah_from":5,"ayah_to":8,"source":"test","tags":["comfort","hope"]},
          {"id":"t_h1","type":"hadith","ref":"bukhari:1","source":"test","tags":["hardship"]}
        ]
        """;
        Files.writeString(corpusPath, corpus);
        svc = new LedgerService(ledger, om, corpusPath);

        v2286 = svc.corpus().stream().filter(c -> c.id.equals("t_2_286")).findFirst().orElseThrow();
        v72327 = svc.corpus().stream().filter(c -> c.id.equals("t_7_23_27")).findFirst().orElseThrow();
        v72528 = svc.corpus().stream().filter(c -> c.id.equals("t_7_25_28")).findFirst().orElseThrow();
        v715 = svc.corpus().stream().filter(c -> c.id.equals("t_7_1_5")).findFirst().orElseThrow();
        h1 = svc.corpus().stream().filter(c -> c.id.equals("t_h1")).findFirst().orElseThrow();
        today = LocalDate.of(2026, 12, 8);
    }

    private Episode verse(String ref, String surah, int from, int to, String date) {
        Episode e = new Episode();
        e.date = date;
        e.type = "verse";
        e.ref = ref;
        e.surah = surah;
        e.ayah_from = from;
        e.ayah_to = to;
        e.source = "t";
        e.context = "x";
        return e;
    }

    @Test
    void top5ReturnsFiveDistinct() {
        var top = svc.top(5, java.util.List.of("hardship", "comfort"), today);
        assertEquals(5, top.size());
        assertEquals(5, top.stream().map(r -> r.candidate().id).distinct().count());
    }

    @Test
    void exactRepeatBlockedWithin30d() {
        var used = java.util.List.of(verse("2:286", "2", 286, 286, "2026-12-08"));
        var v = svc.canUse(v2286, today, used);
        assertFalse(v.ok());
        assertTrue(v.reason().contains("exact repeat 0d < 30d"));
    }

    @Test
    void overlap21dAllowed() {
        // author's case: 7:25-28 explained 21 days ago -> 7:23-27 today = OK (>= 14d)
        var used = java.util.List.of(verse("7:25-28", "7", 25, 28, "2026-11-17"));
        assertTrue(svc.canUse(v72327, today, used).ok());
    }

    @Test
    void overlap5dBlocked() {
        var used = java.util.List.of(verse("7:25-28", "7", 25, 28, "2026-12-03"));
        var v = svc.canUse(v72327, today, used);
        assertFalse(v.ok());
        assertTrue(v.reason().contains("overlap 5d < 14d"));
    }

    @Test
    void sameSurahDisjointAllowedWithPenalty() {
        var used = java.util.List.of(verse("7:25-28", "7", 25, 28, "2026-12-07"));
        assertTrue(svc.canUse(v715, today, used).ok());
        // v715 (surah 7, tags=[hope]): 1 tag hit = 2.0, minus same-surah soft -0.5 = 1.5
        double penalized = svc.score(v715, java.util.Set.of("hope"), today, used).score();
        // v2286 (surah 2, tags=[hardship,comfort]): no tag hit, NO surah penalty = 0.0
        double clean = svc.score(v2286, java.util.Set.of("hope"), today, used).score();
        assertEquals(1.5, penalized, 0.001);
        assertEquals(0.0, clean, 0.001);
    }

    @Test
    void hadithInterval45dBlocksSeed() {
        // bukhari:1 seeded 2026-11-25 (13 days before today) -> blocked (< 45d)
        var v = svc.canUse(h1, today, ledger.read());
        assertFalse(v.ok());
        assertTrue(v.reason().contains("13d < 45d"));
    }
}
