package com.jaisal.lesson;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Objects;
import java.util.Set;

/** THE "INTERVAL PROGRAM" (D393) — Java, not a Python wrapper:
 *  hard gates (exact-repeat interval + same-surah overlap) + soft scoring + TOP-N.
 *  Ported 1:1 from utilities/lesson_ledger.py; rules are DATA + MATH (Knobs.java),
 *  so both languages implement the same contract. Parity is enforced by
 *  LedgerServiceTest (the author's exact overlap case included). */
@Service
public class LedgerService {

    public record Verdict(boolean ok, String reason) {
    }

    public record Scored(double score, String note) {
    }

    public record Ranked(Candidate candidate, double score, String reason) {
    }

    private final Ledger ledger;
    private final ObjectMapper om;
    private final Path corpusPath;

    public LedgerService(Ledger ledger, ObjectMapper om, Path corpusPath) {
        this.ledger = ledger;
        this.om = om;
        this.corpusPath = corpusPath;
    }

    public List<Candidate> corpus() {
        return ledger.readCorpus(corpusPath);
    }

    public Verdict canUse(Candidate c, LocalDate today, List<Episode> used) {
        // 1) exact ref repeat (verse / hadith / story / calendar)
        for (Episode r : used) {
            if (Objects.equals(r.ref, c.id) || Objects.equals(r.ref, c.ref)) {
                long gap = ChronoUnit.DAYS.between(LocalDate.parse(r.date), today);
                int need = Knobs.MIN_INTERVAL_DAYS.getOrDefault(c.type, 30);
                if (gap < need) {
                    return new Verdict(false, "exact repeat " + gap + "d < " + need + "d (type=" + c.type + ")");
                }
            }
        }
        // 2) same-surah OVERLAP (author's case: 7:25-28 explained -> 7:23-27 later OK only if >= 14d)
        if ("verse".equals(c.type) && c.surah != null && !c.surah.isEmpty()) {
            int cf = c.ayah_from;
            int ct = c.ayah_to > 0 ? c.ayah_to : c.ayah_from;
            Long worst = null;
            for (Episode r : used) {
                if (!"verse".equals(r.type) || !String.valueOf(r.surah).equals(c.surah)) {
                    continue;
                }
                int a = r.ayah_from, b = r.ayah_to;
                if (a <= 0 || b <= 0) {
                    continue;
                }
                if (Math.max(cf, a) <= Math.min(ct, b)) {
                    long gap = ChronoUnit.DAYS.between(LocalDate.parse(r.date), today);
                    if (worst == null || gap < worst) {
                        worst = gap;
                    }
                }
            }
            if (worst != null && worst < Knobs.OVERLAP_MIN_DAYS) {
                return new Verdict(false, "same-surah overlap " + worst + "d < " + Knobs.OVERLAP_MIN_DAYS + "d");
            }
        }
        return new Verdict(true, "ok");
    }

    public Scored score(Candidate c, Set<String> contextTags, LocalDate today, List<Episode> used) {
        double s = 0.0;
        List<String> hits = new ArrayList<>();
        if (c.tags != null) {
            for (String t : c.tags) {
                if (contextTags.contains(t)) {
                    hits.add(t);
                }
            }
        }
        s += Knobs.TAG_HIT_WEIGHT * hits.size();
        StringBuilder note = new StringBuilder(hits.isEmpty()
                ? "no direct tag hit (general comfort lane)"
                : hits.size() + " tag hit(s): " + String.join(",", hits));
        if ("verse".equals(c.type) && c.surah != null && !c.surah.isEmpty()) {
            for (Episode r : used) {
                if ("verse".equals(r.type) && String.valueOf(r.surah).equals(c.surah)) {
                    s -= Knobs.SURAH_SOFT_PENALTY;
                    note.append("; same-surah soft -0.5");
                    break;
                }
            }
        }
        for (Episode r : used) {
            Set<String> usedTags = new HashSet<>();
            if (r.context != null) {
                for (String t : r.context.split(",")) {
                    if (!t.isBlank()) {
                        usedTags.add(t.trim());
                    }
                }
            }
            boolean intersects = usedTags.stream().anyMatch(contextTags::contains);
            if (intersects && ChronoUnit.DAYS.between(LocalDate.parse(r.date), today) < Knobs.CONTEXT_REPEAT_DAYS) {
                s -= Knobs.CONTEXT_PENALTY;
                note.append("; same-context recent -1.0");
                break;
            }
        }
        return new Scored(Math.round(s * 100.0) / 100.0, note.toString());
    }

    /** THE BEST N (D393 contract: TOP 5 -> AUTHOR PICKS 1 FROM THESE). */
    public List<Ranked> top(int n, List<String> contextTags, LocalDate today) {
        Set<String> tags = new HashSet<>(contextTags);
        List<Episode> used = ledger.read();
        List<Ranked> rows = new ArrayList<>();
        for (Candidate c : corpus()) {
            Verdict v = canUse(c, today, used);
            if (!v.ok()) {
                continue;
            }
            Scored s = score(c, tags, today, used);
            rows.add(new Ranked(c, s.score(), s.note()));
        }
        rows.sort((x, y) -> {
            int byScore = Double.compare(y.score(), x.score());
            return byScore != 0 ? byScore : x.candidate().id.compareTo(y.candidate().id);
        });
        return rows.size() > n ? rows.subList(0, n) : rows;
    }

    /** The author's CSV view (his xlsx columns) — a VIEW, never the truth (D393). */
    public Path exportCsv(List<Episode> rows, Path out) {
        StringBuilder sb = new StringBuilder();
        sb.append("date,type,verse_ref,surah,ayah_from,ayah_to,source,context,title,file,status,notes\n");
        for (Episode r : rows) {
            sb.append(String.join(",",
                    csv(r.date), csv(r.type), csv(r.ref), csv(r.surah),
                    String.valueOf(r.ayah_from), String.valueOf(r.ayah_to),
                    csv(r.source), csv(r.context), csv(r.title), csv(r.file),
                    csv(r.status), csv(r.notes)));
            sb.append("\n");
        }
        try {
            if (out.getParent() != null) {
                Files.createDirectories(out.getParent());
            }
            Files.writeString(out, sb.toString(), StandardCharsets.UTF_8);
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
        return out;
    }

    private static String csv(String v) {
        if (v == null) {
            v = "";
        }
        if (v.contains(",") || v.contains("\"") || v.contains("\n")) {
            v = "\"" + v.replace("\"", "\"\"") + "\"";
        }
        return v;
    }
}
